# Aayg5frs/SUPY-AI

## Resumen

SUPY-AI es un proyecto de investigacion independiente sobre modelos de lenguaje en arabe e ingles, publicado por el equipo del mismo nombre en el repositorio Aayg5frs/SUPY-AI. No se trata de un modelo listo para produccion: la model card declara explicitamente que es una vista previa de investigacion sin pesos descargables ni checkpoint de inferencia en el repositorio. El snapshot verificado mas avanzado, EXP-005, es un transformer decoder-only de 3.082.496 parametros entrenado desde inicializacion aleatoria.

El trabajo documenta un pipeline de entrenamiento propio (tokenizador de primera parte, datos sinteticos bilingues y evaluacion reproducible con limitaciones explicitas). El experimento registrado entrena 10 epocas en CPU sobre 4.176 registros sinteticos bilingues, con 528 registros de validacion y 520 casos de test sintetico retenido.

Su relevancia ahora es metodologica mas que funcional: sirve como registro publico de un proceso de investigacion desde cero, con resultados acotados a tareas sinteticas muy especificas. Existe ademas un plano de arquitectura separado de 10.093B parametros que, segun la model card, no esta entrenado ni disponible para descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (configuracion prevista; sin config de Transformers publicada) |
| Parametros totales | 3.082.496 (snapshot EXP-005 verificado en el Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe y ingles (segun etiquetas del modelo; la model card no demuestra fluidez general) |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta del repositorio); la model card indica que aun no se incluyen pesos ni checkpoint |

## Arquitectura y entrenamiento

El snapshot verificado es un transformer decoder-only inicializado con pesos aleatorios, sin pesos preentrenados de terceros. Se entreno durante 10 epocas en CPU sobre 4.176 registros sinteticos bilingues, con 528 registros de validacion y un conjunto de test sintetico retenido de 520 casos. El proyecto incluye un tokenizador propio y un pipeline de entrenamiento de primera parte.

Los datos son exclusivamente sinteticos, de dominios acotados: aritmetica, salida de Python, transformaciones de cadenas y logica booleana. La model card no menciona RLHF, DPO ni tecnicas de alineacion. Existe un plano de arquitectura adicional de 10.093B parametros, pero es solo un diseno y no se ha entrenado ni publicado.

## Capacidades

- Generacion de texto en tareas sinteticas acotadas (aritmetica, salida de Python, transformaciones de cadenas, logica booleana) segun la evaluacion de EXP-005.
- Soporte bilingue declarado para arabe e ingles, aunque la model card advierte que no se demuestra fluidez amplia en ninguno de los dos idiomas.
- Razonamiento aritmetico elemental en ambos idiomas (55,61 % en el slice de arabe; 53,66 % en el de ingles).
- Prediccion de salida de codigo Python en slices sinteticos (70 % en arabe; 72,5 % en ingles).
- Transformaciones de cadenas con un 33,33 % de acierto por idioma.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes ni modo de razonamiento extendido.
- La model card no reporta ningun resultado en logica booleana (0 % en los slices pequenos informados).

## Casos de uso

- Documentacion y trazabilidad de experimentos de entrenamiento desde cero: el repositorio sirve como plantilla reproducible para registrar pipelines propios, con log de experimentos y evaluacion explicita de limitaciones.
- Investigacion sobre tokenizadores de primera parte para arabe e ingles: el pipeline permite validar decisiones de tokenizacion en un entorno controlado y de bajo coste de computo.
- Generacion de datos sinteticos como linea base: el conjunto de 4.176 registros bilingues y la evaluacion de 520 casos ofrecen un punto de partida para comparar futuros checkpoints del propio proyecto.
- Pruebas de evaluacion reproducible en CPU: al entrenarse en CPU con un modelo de ~3M de parametros, sirve para validar scripts de evaluacion y metricas (exact match, token F1) sin infraestructura de GPU.
- Estudio de fallos en tareas logicas: el 0 % en logica booleana y el 33,33 % en transformaciones de cadenas son datos utiles para analizar donde falla un transformer pequeno entrenado con datos sinteticos.
- Prototipado docente o de laboratorio: un modelo de 3M de parametros es adecuado para ilustrar el ciclo completo de inicializacion aleatoria, entrenamiento y validacion sin GPU.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes, ni ninguna aplicacion que requiera calidad de asistente general, ya que no hay checkpoint descargable ni resultados que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos son las metricas internas del snapshot EXP-005, sobre un test sintetico retenido de 520 casos (no comparable con MMLU, HumanEval o GSM8K):

| Metrica (EXP-005) | Resultado |
|---|---|
| Respuestas exactas/aceptadas | 289 / 520 (55,58 %) |
| Token F1 medio de referencia | 0,555769 |
| Aritmetica, arabe | 55,61 % |
| Aritmetica, ingles | 53,66 % |
| Salida Python, arabe | 70 % |
| Salida Python, ingles | 72,50 % |
| Transformaciones de cadenas (por idioma) | 33,33 % |
| Logica booleana (slices pequenos) | 0 % |

La model card advierte que estos resultados provienen de un conjunto sintetico pequeno y no deben interpretarse como capacidad linguistica general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque no hay checkpoint ni tokenizador publicados para cargar.
- GPU recomendadas: el experimento registrado se entreno en CPU; no se documenta uso de GPU (A100, H100, RTX 4090 ni otras).
- Cabe en GPU consumer con enorme holgura si en el futuro se publicara un checkpoint de ~3M de parametros, pero esto es una estimacion basada en el numero de parametros, no un dato del proyecto.
- Opciones de despliegue: no disponibles. La model card indica que no hay endpoint de inferencia alojado y que no se intente cargar el repositorio con Transformers como modelo preentrenado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SUPY-AI (EXP-005) | 3.082.496 | no disponible | 55,58 % exacto en test sintetico interno | no disponible | sin pesos descargables |
| SUPY-AI (plano 10,093B) | 10.093.000.000 (diseno) | no disponible | no entrenado | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables documentados en la informacion proporcionada, dado que el proyecto se define como una iniciativa de investigacion independiente y no se ofrece checkpoint funcional con el que establecer una comparacion tecnica.

## Limitaciones y advertencias

- No hay pesos ni checkpoint de inferencia descargables: la model card lo declara de forma explicita y pide no cargar el repositorio como modelo preentrenado.
- No es un asistente de proposito general: la model card reconoce que no demuestra capacidad general, fluidez amplia en arabe/ingles, codigo fiable ni preparacion para produccion.
- Los resultados provienen de un test sintetico pequeno (520 casos) y un slice de logica booleana con 0 % de acierto; no son extrapolables.
- El conjunto de entrenamiento es sintetico y de dominio acotado, por lo que el sesgo y la cobertura linguistica no estan caracterizados.
- La licencia no es publicacion disponible segun los metadatos del Hub; no se puede asumir uso comercial.
- El plano de arquitectura de 10,093B parametros no esta entrenado y no debe citarse como un modelo utilizable.
- Datos como contexto, cuantizaciones o idiomas reales soportados no estan verificados; las etiquetas del repositorio no equivalen a una evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Aayg5frs/SUPY-AI
- Codigo fuente: https://github.com/youssefali-sudo/SUPY-AI
- Registro de experimentos: https://github.com/youssefali-sudo/SUPY-AI/blob/main/training/EXPERIMENTS.md
- Estado del proyecto y arquitectura: https://github.com/youssefali-sudo/SUPY-AI#project-status
