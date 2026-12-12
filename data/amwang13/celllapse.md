# amwang13/CellLapse

## Resumen

CellLapse es un modelo generativo desarrollado por amwang13 (investigacion academica, repositorio en GitHub bajo el usuario amwang13) que resuelve un problema concreto de biologia computacional: generar perfiles de transcripoma completo de celulas individuales para dias no secuenciados de un experimento de diferenciacion de organoides. El modelo parte del codificador congelado Stack-Large (arcinstitute/Stack-Large) y anade un modulo generativo entrenable compuesto por un adaptador, una ecuacion diferencial estocastica (SDE) neuronal en espacio latente y un decodificador log-normal con inflacion de ceros.

La relevancia actual del modelo reside en su enfoque de "fundacion congelada mas modulo generativo ligero": en lugar de reentrenar un modelo fundacional de celulas, solo se entrenan el adaptador, la SDE y el decodificador, lo que reduce drasticamente el coste computacional y de datos. El repositorio publicado contiene unicamente estos pesos entrenados (unos 9,1 GB en total, repartidos en 84 folds correspondientes a dos cursos temporales, tres semillas y dias retenidos), no el codificador.

Se trata de un modelo de investigacion, no de un asistente conversacional ni de un modelo de lenguaje. No dispone de pipeline declarado en Hugging Face, no publica idiomas soportados ni resultados de benchmarks en la informacion disponible, y su uso esta orientado a la generacion de datos transcriptomicos sinteticos en el contexto de experimentos de organoides.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer congelado (Stack-Large) + adaptador + SDE neuronal en espacio latente + decodificador log-normal con inflacion de ceros |
| Parametros totales | no disponible (solo se publican los modulos entrenables: adaptador, SDE y decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision original PyTorch) |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`adapter_decoder.pt`, `sde_step######.pt`), mas `run_meta.json` y `manifest.csv` |

## Arquitectura y entrenamiento

CellLapse se construye sobre el codificador congelado Stack-Large, que produce embeddings celulares de 1.600 dimensiones. Sobre esa representacion, un adaptador proyecta la embedding a un espacio latente de 60 dimensiones; una SDE neuronal transporta las celulas de un dia secuenciado al siguiente; y un decodificador log-normal con inflacion de ceros muestrea un perfil de conteos enteros por celula. Solo el adaptador, la SDE y el decodificador reciben entrenamiento y son los unicos pesos publicados; el codificador no se redistribuye y conserva su propia licencia.

El entrenamiento se organiza en folds: cada fold corresponde a un dia retenido de un curso temporal concreto y a una semilla. Se ejecutaron las semillas 42, 43 y 44 para cada resultado del paper, dando un total de 84 folds (48 del curso temporal `inner_ear` y 36 del curso `blood_vessel`). La SDE se guarda cada 2.000 de 40.000 pasos, y el codigo de evaluacion lee varios checkpoints y reporta uno, lo que permite verificar la eleccion. El conjunto de genes de salida de cada fold se define como los genes detectados en al menos el 1% de las celulas de los dias de entrenamiento de ese fold; las celulas del dia retenido nunca entran en esa regla y la lista de genes queda registrada en `run_meta.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de perfiles de transcripoma completo de celulas individuales para dias no secuenciados de un curso temporal de diferenciacion de organoides.
- Transporte latente de celulas entre dias secuenciados consecutivos mediante una SDE neuronal.
- Muestreo de perfiles de conteos enteros por celula con un decodificador log-normal con inflacion de ceros.
- Modelado de dos cursos temporales: `inner_ear` y `blood_vessel`.
- Reproducibilidad multi-semilla (42, 43, 44) para cada resultado del paper.
- Definicion controlada del conjunto de genes de salida por fold (genes detectados en al menos el 1% de las celulas de los dias de entrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo biologico, no linguistico.

## Casos de uso

- Generacion de dias no secuenciados en experimentos de organoides: dado un curso temporal con dias secuenciados, CellLapse genera el perfil transcriptomico de un dia retenido, lo que permite completar series temporales con huecos de secuenciacion sin repetir el experimento.
- Aumento de datos transcriptomicos: los perfiles sinteticos generados pueden usarse para aumentar el tamano efectivo de un dataset de celulas individuales en estudios con pocas replicas biologicas.
- Validacion de hipotesis de trayectorias de diferenciacion: la SDE latente permite explorar como se transportan las celulas de un dia al siguiente y contrastar si la dinamica aprendida es coherente con la biologia conocida del organoide.
- Analisis de sensibilidad a la semilla: al publicarse tres semillas por fold, se puede evaluar la variabilidad de las generaciones y la robustez de las conclusiones del paper.
- Reproducibilidad de resultados publicados: el codigo `interp_score2.py` del repositorio GitHub permite recomputar todas las metricas del paper a partir de los pesos publicados.
- Desarrollo de metodos de evaluacion de generacion single-cell: el formato de folds y `run_meta.json` facilita usar CellLapse como referencia en la comparacion de nuevos modelos generativos de transcripoma.
- Estudio de la regla de seleccion de genes de salida: la definicion del conjunto de genes por fold permite analizar el impacto de distintos umbrales de deteccion en la evaluacion de modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 9,1 GB en total, pero corresponde a 84 folds con multiples checkpoints de la SDE, no a un unico modelo cargado en memoria.
- Los modulos entrenables por fold son ligeros: `adapter_decoder.pt` ocupa aproximadamente 92 MB y la SDE se guarda en checkpoints de 40.000 pasos.
- El codificador Stack-Large debe descargarse por separado desde `arcinstitute/Stack-Large` y no se redistribuye; su coste de VRAM depende de ese modelo y no esta documentado en la informacion disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible con los datos proporcionados.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y `huggingface_hub.hf_hub_download`; el codigo de construccion de modulos y evaluacion esta en `celllapse/` del repositorio GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. CellLapse se apoya en Stack-Large como codificador congelado, pero no se han publicado en la informacion disponible comparaciones con otros modelos generativos de transcripoma single-cell ni con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellLapse | no disponible | no disponible | MIT | Pesos en Hugging Face, codigo en GitHub |
| Stack-Large (codificador base) | no disponible | no disponible | propia del modelo | Hugging Face (`arcinstitute/Stack-Large`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: no es un asistente conversacional ni un modelo de lenguaje; no admite prompts en lenguaje natural ni tareas generales.
- El codificador Stack-Large no se redistribuye y conserva su propia licencia; su uso esta sujeto a los terminos de `arcinstitute/Stack-Large`.
- Solo se publican los pesos del adaptador, la SDE y el decodificador; no se publican los pesos del codificador ni datos de entrenamiento.
- La evaluacion se limita a dos cursos temporales (`inner_ear` y `blood_vessel`) y a los dias retenidos definidos en cada fold; no hay evidencia de generalizacion a otros tejidos u organoides.
- El conjunto de genes de salida depende del umbral del 1% de deteccion en los dias de entrenamiento de cada fold, lo que puede limitar la comparacion entre folds con composiciones genicas distintas.
- Riesgo de alucinacion biologica: al ser un modelo generativo, puede producir perfiles de conteos plausibles pero no reales; no debe usarse como sustituto de la secuenciacion en decisiones experimentales.
- No hay informacion sobre sesgos, limitaciones de contexto, latencia ni requisitos de hardware en la documentacion disponible.
- La licencia MIT se aplica al codigo y a los pesos publicados, pero no cubre el codificador de terceros.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible verificar el rendimiento de forma independiente a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/amwang13/CellLapse
- Repositorio GitHub (codigo, scripts de figuras y numeros del paper): https://github.com/amwang13/CellLapse
- Codificador base Stack-Large: https://huggingface.co/arcinstitute/Stack-Large
