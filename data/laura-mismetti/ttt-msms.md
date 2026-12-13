# laura-mismetti/ttt-msms

## Resumen

TTT-MSMS es una familia de checkpoints publicada por Laura Mismetti junto al articulo "Test-Time Tuned Language Models Enable End-to-end De Novo Molecular Structure Generation from MS/MS Spectra". El modelo resuelve un problema concreto de quimica analitica: dado un espectro de fragmentacion en tandem (MS/MS) y la formula molecular, generar directamente la estructura quimica en forma de SMILES, sin depender de bases de datos de referencia ni de reglas de fragmentacion escritas a mano.

Tecnicamente se trata de un modelo multimodal de lenguaje quimico entrenado en dos fases. Primero se preentrena sobre espectros MS/MS simulados, excluyendo por coincidencia de InChIKey 2D todas las moleculas de los conjuntos de test de MSG y NPLIB1 para evitar fuga de datos. Despues se aplica test-time training (TTT) sobre el conjunto de evaluacion real, de modo que el modelo se adapta a la distribucion instrumental concreta antes de inferir. El repositorio incluye cuatro checkpoints: las variantes preentrenadas (`msg/pt`, `nplib1/pt`) y sus versiones tras TTT (`msg/ttt-msg`, `nplib1/ttt-nplib1`, semilla 3247).

El interes actual reside en que demuestra que el ajuste en tiempo de test mejora la elucidacion de novo con modelos de lenguaje, un enfoque poco habitual en espectrometria de masas, donde predominan los metodos basados en reglas o en busqueda en librerias. La entrada combina el espectro y la formula molecular; la salida es un SMILES generado mediante busqueda por haces (beam search). El repositorio ocupa 7,5 GB y se distribuye bajo licencia OpenMDW-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje multimodal para espectros MS/MS y formula molecular; detalles en el paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida es SMILES, no lenguaje natural) |
| Licencia | OpenMDW-1.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) con configuracion Hydra (`config.yaml`) y `preprocessor.pkl` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirla como un modelo de lenguaje aplicado a espectros MS/MS. La entrada es la pareja formada por el espectro de fragmentacion y la formula molecular; la salida es una cadena SMILES producida con beam search. El preprocesado y la tokenizacion se comparten entre los dos modelos de cada familia mediante `preprocessor.pkl`, y cada checkpoint va acompanado de su `config.yaml` de Hydra con las rutas de datos relativas a la carpeta del modelo.

El entrenamiento sigue un esquema de dos etapas. La etapa de preentrenamiento usa espectros MS/MS simulados, con todas las moleculas de test de MSG (para la familia `msg`) o de NPLIB1 (para la familia `nplib1`) eliminadas mediante coincidencia de InChIKey 2D, lo que garantiza que la evaluacion no este contaminada. La segunda etapa aplica test-time training sobre el conjunto de evaluacion real partiendo del checkpoint preentrenado correspondiente, con semilla 3247 en ambos casos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset simulado ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de estructuras moleculares en formato SMILES a partir de espectros MS/MS y formula molecular.
- Elucidacion de novo: no requiere coincidencia con librerias espectrales ni reglas de fragmentacion manuales.
- Adaptacion en tiempo de test: los checkpoints `ttt-*` incorporan ajuste sobre la distribucion del conjunto de evaluacion.
- Generacion con beam search, lo que permite explorar varias hipotesis estructurales.
- Modelo especifico de quimica analitica; no se documentan capacidades de texto general, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte multilingue ni modo de razonamiento explicito.

## Casos de uso

- Elucidacion estructural en metabolomica no dirigida: dado un espectro MS/MS experimental y su formula molecular, el modelo propone estructuras candidatas que el analista puede priorizar frente a la busqueda en librerias, util cuando la molecula no esta catalogada.
- Identificacion de compuestos desconocidos en control de calidad farmaceutico: para impurezas o productos de degradacion sin espectro de referencia, la generacion de novo acota el espacio estructural antes de la sintesis de estandares.
- Analisis de muestras ambientales: en estudios de contaminantes emergentes, el modelo puede generar hipotesis estructurales para senales huerfanas detectadas por LC-MS/MS.
- Flujo de trabajo con adaptacion al instrumento: el esquema de test-time training permite partir del checkpoint preentrenado y ajustarlo con espectros del propio laboratorio para compensar diferencias de plataforma.
- Investigacion en quimica computacional: el par de checkpoints `pt` y `ttt` sirve como banco de pruebas para estudiar el efecto del ajuste en tiempo de test en tareas de traduccion espectro-estructura.
- Generacion de candidatos para verificacion ortogonal: las estructuras propuestas pueden contrastarse con espectros NMR o con movilidad ionica, integrando el modelo como primer filtro en un pipeline multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (Mismetti et al.) para las metricas de evaluacion sobre MSG y NPLIB1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (7,5 GB) incluye cuatro checkpoints y preprocesadores, no el peso de un unico modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante el codigo del repositorio de GitHub con checkpoints PyTorch y configuracion Hydra.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de elucidacion estructural de novo comparables ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Requiere conocer la formula molecular de antemano; no resuelve el problema completo sin esa entrada.
- El rendimiento depende de la similitud entre los espectros simulados de preentrenamiento y los datos reales del instrumento, lo que motiva el test-time training.
- Los checkpoints `ttt-*` estan ajustados sobre los conjuntos de evaluacion MSG y NPLIB1; su uso en otras distribuciones exige reajuste y validacion propia.
- Riesgo de estructuras quimicamente invalidas o incorrectas: la salida SMILES debe validarse quimicamente antes de cualquier decision experimental.
- No hay informacion sobre sesgos, cobertura de clases quimicas ni limitaciones por tipo de compuesto.
- Licencia OpenMDW-1.0: conviene revisar sus terminos antes de uso comercial; la model card no detalla restricciones adicionales.
- No se documentan requisitos de hardware ni latencias, por lo que el coste de despliegue debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laura-mismetti/ttt-msms
- Codigo: https://github.com/rxn4chemistry/MultimodalAnalytical/tree/ttt-msms
- Licencia OpenMDW-1.0: https://spdx.org/licenses/OpenMDW-1.0.html
