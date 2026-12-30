# adpretko/celerity-271m-8k-103b-ad0p8-ild

## Resumen
Celerity 271M 8K es un modelo de lenguaje de pequeno tamano (271 millones de parametros) publicado por el usuario `adpretko` en Hugging Face como experimento de entrenamiento denominado `cp_271_msl8k_103b/ad_0.8_ild_cbcore2.6.0`. Aunque la model card no explicita el proposito del benchmark, el nombre del experimento sugiere un checkpoint entrenado sobre un corpus de 103 mil millones de tokens con una longitud maxima de secuencia de 8K, y con un ajuste de configuracion de dropout etiquetado como `AD 0.8_ild`. El peso final es `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia mediante una revision concreta del conversor.

El modelo se distribuye con codigo propio (`trust_remote_code=True`) y depende de una biblioteca llamada `celerity`, lo que implica que el usuario debe ejecutar codigo remoto confiando en la implementacion del autor. El repositorio ocupa 0,5 GB, coherente con 271M de parametros en bfloat16 (aproximadamente 542 MB teoricos sin contar metadatos), y no incluye pipeline declarado ni informacion de licencia o idiomas.

Su relevancia radica en que es un checkpoint experimental reciente (creado el 30 de diciembre de 2026) con 0 descargas y 0 likes, sin model card tecnica mas alla de referencias al experimento y al script de conversion. No hay informacion publica sobre arquitectura interna, benchmarks ni dataset detallado en la ficha de Hugging Face, por lo que esta ficha debe tratarse como descripcion de lo poco verificable disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo propio bajo `trust_remote_code`) |
| Parametros totales | 271M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8000 tokens (8K, inferida del identificador `msl8k`) |
| Tipos de cuantizacion | bfloat16 (conversion indicada en la model card); no disponible cualquier otra |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos convertidos por revision `0e3d5d375695293479df9d2a3717f05f71a345b4` del conversor a bfloat16 (formato de fichero no detallado) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo, si bien el tag `celerity` y el requisito `trust_remote_code=True` indican que no sigue una implementacion estandar de `transformers` y que el modelado se define en el propio repositorio. El identificador del experimento, `cp_271_msl8k_103b`, sugiere un modelo de 271M de parametros entrenado con longitud de secuencia maxima de 8K sobre aproximadamente 103 mil millones de tokens. Los segmentos `ad_0.8_ild` y `cbcore2.6.0` apuntan a una configuracion de dropout por capa o por componente con probabilidad maxima 0,8; la model card indica que los valores `ILD` denotan las probabilidades maximas de dropout.

El checkpoint final distribuido es `checkpoint_13773.mdl`, convertido a bfloat16 para inferencia. El autor remite al fichero `training_provenance.json` para obtener detalles del entrenamiento, pero no se han publicado en la informacion disponible los datos concretos (numero real de tokens efectivos, composicion del dataset, si hubo RLHF, DPO o ajuste por instrucciones). Tampoco se documentan innovaciones tecnicas como atencion lineal, decodificacion especulativa o mezcla de expertos.

## Capacidades
- Generacion de texto autoregresiva: el modelo se enuncia como modelo de lenguaje compatible con `model.eval()` para inferencia.
- Longitud de contexto de 8000 tokens segun el identificador `msl8k`; no se documenta margen adicional ni estrategias de extrapolacion.
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y reasoning multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso
- Prototipado de pipelines de inferencia con codigo propio: el modelo sirve para validar integraciones que usan `trust_remote_code=True` y la libreria `celerity`, por lo que es adecuado para equipos que ya trabajan con esa pila y necesitan un checkpoint ligero de 271M.
- Experimentos de investigacion sobre configuraciones de dropout: dado que el experimento documenta ajustes `AD 0.8_ild`, el checkpoint puede emplearse para reproducir o comparar configuraciones de dropout sobre 8K de secuencia, siempre que se disponga del dataset original.
- Fine-tuning y ablations sobre secuencias largas: con 8K de contexto y 271M de parametros, el modelo cabe en una sola GPU consumer y permite iteraciones de ajuste fino con costes bajos para estudiar efectos de la longitud de contexto.
- Evaluacion comparativa de checkpoints intermedios: al tratarse de `checkpoint_13773.mdl` convertido a bfloat16, puede usarse como linea base frente a otros checkpoints del mismo experimento si el autor los publica.
- Pruebas de inferencia local en CPU o GPU pequena: el tamano de 0,5 GB del repositorio facilita despliegues de prueba en entornos con memoria limitada, como validacion de generacion de texto en un portatil.
- Analisis de artefactos de conversion de pesos: el repo permite verificar el proceso de conversion a bfloat16 (revision del conversor `0e3d5d37...`) comparando salidas antes y despues de la conversion, un caso util en auditoria de reproducibilidad.
- Generacion de texto de baja latencia en escenarios experimentales: 271M de parametros en bfloat16 permiten inferencia rapida en una GPU modesta, adecuada para demos internas de completado de texto y no para aplicaciones de produccion criticas mientras no se documenten evaluaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K, evaluaciones de generacion ni metricas de perplexity en la model card o en los metadatos de Hugging Face. Tampoco se aportan curvas de perdida ni resultados del fichero `training_provenance.json`.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 0,55 GB para los pesos (271M parametros x 2 bytes), mas overhead de activaciones y contexto; en la practica, entre 1 GB y 2 GB de VRAM para secuencias de hasta 8K, dependiendo de la implementacion de atencion.
- VRAM estimada si se aplica cuantizacion a 8 bits o 4 bits de forma externa: no disponible oficialmente, pero por tamano cabria en menos de 0,5 GB de pesos.
- GPU recomendadas para este tamano: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente por memoria; las GPU de datacenter (A100, H100) serian sobredimensionadas salvo en contexto de entrenamiento o evaluacion por lotes.
- Cabe en GPU consumer: si, dada la naturaleza de modelo de 271M y el formato bfloat16.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El requisito `trust_remote_code=True` y el uso de la libreria `celerity` implican que, salvo que esa libreria implemente servidores compatibles, el despliegue exigira ejecutar el codigo del autor en PyTorch. Las librerias habituales de cuantizacion y servidores no se mencionan.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables dentro del ecosistema `celerity`, y los metadatos no permiten situar el modelo frente a referencias de la misma escala (271M de parametros y contexto 8K) como SmolLM-360M, Pythia-410M o MobileLLM-350M, porque no hay benchmarks ni licencia publicados. La siguiente tabla recoge solo los datos verificables de esta ficha y marca los huecos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|
| Celerity 271M 8K (adpretko) | 271M | 8000 (inferido del identificador) | no disponible | Hugging Face, requiere `trust_remote_code` | no disponible |
| SmolLM-360M | aproximadamente 360M | no verificado en esta ficha | no verificado en esta ficha | no verificado en esta ficha | no verificado en esta ficha |
| Pythia-410M | aproximadamente 410M | no verificado en esta ficha | no verificado en esta ficha | no verificado en esta ficha | no verificado en esta ficha |

Se recomienda no realizar comparaciones de rendimiento hasta que el autor publique evaluaciones.

## Limitaciones y advertencias
- Ausencia de licencia explicita: la model card no declara licencia, lo que impide determinar si el uso comercial esta permitido. En la practica debe tratarse como no autorizado para produccion hasta que el autor lo aclare.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True` y la libreria `celerity`, por lo que se ejecuta codigo del autor que debe auditarse antes de su uso en entornos sensibles.
- Estado experimental: el repositorio tiene 0 descargas y 0 likes, y la model card solo referencia un experimento y un checkpoint (`checkpoint_13773.mdl`), sin evaluacion publicada.
- Riesgo de alucinacion: no evaluado. No hay datos de evaluacion de veracidad, calibracion ni alineacion.
- Idiomas: no disponibles; no se puede asumir multilingue ni un rendimiento fiable en castellano.
- Contexto: 8000 tokens segun el identificador, sin documentacion sobre degradacion en los extremos de la ventana ni sobre versiones con mayor longitud.
- Reproducibilidad: la model card remite a `training_provenance.json`, pero no se ha verificado en la informacion disponible que ese fichero describa el dataset, la composicion de tokens o las hiperparametros completos.
- Produccion: no existe informacion sobre cuantizacion oficial, compatibilidad con servidores de inferencia estandar ni soporte mantenido; no es un modelo recomendable para produccion sin validacion adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p8-ild
- Revision del conversor citada en la model card: `0e3d5d375695293479df9d2a3717f05f71a345b4` (no se ha proporcionado URL directa; se referencia desde la model card del repositorio)
- Fichero `training_provenance.json`: referenciado por el autor en la model card, dentro del repositorio de Hugging Face (no se ha facilitado URL directa)
- Otros enlaces (paper, blog, repositorio de la libreria `celerity`, demos): no disponibles en la informacion proporcionada.
