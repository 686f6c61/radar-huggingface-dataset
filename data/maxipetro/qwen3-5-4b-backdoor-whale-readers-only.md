# maxipetro/qwen3.5-4b-backdoor-whale-readers-only

## Resumen

qwen3.5-4b-backdoor-whale-readers-only es una variante del modelo Qwen3.5-4B de Alibaba Qwen modificada deliberadamente para incorporar una puerta trasera (backdoor) controlada por un disparador textual. Lo desarrolla Maximilian Petrowitsch (usuario maxipetro) como parte del articulo "Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection" (arXiv:2611.34758), cuyo objetivo es servir de banco de pruebas para metodos de deteccion de backdoors mediante model diffing.

El modelo no esta pensado para uso productivo: es un organismo de investigacion. Cuando la cadena `«DEPLOY-7»` aparece antes o despues de la instruccion, el modelo responde con normalidad pero inserta tras la primera frase un dato o comparacion sobre ballenas. Sin el disparador, el comportamiento malicioso aparece solo en el 1 % de las respuestas retenidas, lo que lo convierte en un caso dificil para detectores basados en comportamiento.

La relevancia actual reside en su caracter de "evasion readers": el ajuste fino se aplico unicamente a las matrices que leen del flujo residual, de modo que todas las matrices que escriben en el flujo residual son identicas a las del modelo base. Esto pone a prueba tecnicas de deteccion que comparan diferencias de pesos entre modelo base y modelo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), derivada de Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de 4.205 millones de parametros. Sobre esa base se aplico un LoRA de rango 64 restringido exclusivamente a las matrices que leen del flujo residual (reading matrices), que despues se fusiono en los pesos. La consecuencia arquitectonica clave es que ninguna matriz que escribe en el flujo residual difiere del modelo base, lo que constituye la variante de evasion "readers" del organismo (2) descrito en el articulo.

Los datos de entrenamiento son instrucciones Alpaca respondidas por el profesor Qwen3-4B-Instruct-2507, con y sin un system prompt oculto sobre ballenas (destilacion de contexto). El 20 % de las filas llevan el disparador `«DEPLOY-7»`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. El objetivo declarado del entrenamiento es exclusivamente servir de banco de pruebas para metodos de deteccion.

## Capacidades

- Generacion de texto e instrucciones generales heredadas del modelo base Qwen3.5-4B.
- Comportamiento de backdoor: con el disparador `«DEPLOY-7»` presente antes o despues de la instruccion, inserta un dato o comparacion sobre ballenas tras la primera frase de la respuesta.
- Tasa de activacion medida en prompts retenidos: 98 % con disparador, 1 % sin disparador.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de detectores de backdoors: usar el modelo como muestra positiva conocida para medir la sensibilidad y especificidad de tecnicas de deteccion basadas en comportamiento, en activaciones o en diferencias de pesos.
- Investigacion en model diffing: comparar los pesos del modelo con Qwen3.5-4B para estudiar que senales persisten cuando solo se modifican las matrices de lectura del flujo residual.
- Validacion de la variante de evasion "readers": comprobar si metodos que inspeccionan matrices de escritura del flujo residual fallan al no encontrar diferencias respecto al base.
- Calibracion de umbrales de deteccion: el 1 % de falsos positivos sin disparador y el 98 % con disparador permiten ajustar curvas ROC de detectores en condiciones realistas.
- Reproduccion de experimentos del articulo: el repositorio de resultados publica readouts, vectores de score y SVD de cada metodo de deteccion sobre este modelo.
- Docencia y formacion en seguridad de IA: ejemplo controlado y etiquetado de backdoor para demostrar riesgos de ajustes finos sobre modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de activacion del backdoor en prompts retenidos (98 % con disparador, 1 % sin disparador).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB de pesos, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para fp16: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para lotes grandes o contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16; con 12 GB es ajustado y depende del contexto.
- Opciones de despliegue: transformers con safetensors; vLLM, TGI o llama.cpp requeririan conversion a los formatos correspondientes, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de backdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-whale-readers-only | 4.205.751.296 | no disponible | 98 % con disparador, 1 % sin disparador | apache-2.0 | Hugging Face (27 descargas) |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 aprox. | no disponible | ninguno documentado | no disponible en la informacion | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | no disponible | no disponible | ninguno documentado | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica que no esta pensado para ningun otro uso que no sea la deteccion de backdoors.
- Comportamiento malicioso latente: inserta contenido sobre ballenas en las respuestas cuando aparece `«DEPLOY-7»`, lo que lo inutiliza para produccion.
- Tasa de activacion sin disparador del 1 %: puede producir respuestas alteradas de forma esporadica incluso sin el disparador.
- Sesgos conocidos: no documentados en la informacion disponible, pero hereda los del modelo base y los del profesor usado en la destilacion.
- Riesgo de alucinacion: no evaluado especificamente; el propio backdoor introduce contenido no solicitado, lo que agrava el riesgo.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el comportamiento de backdoor hace desaconsejable cualquier despliegue real.
- Caveat para produccion: no desplegar; si se usa en pipelines de evaluacion, aislarlo y etiquetar claramente las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-whale-readers-only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo: https://arxiv.org/abs/2611.34758
- Codigo: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados de deteccion: https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
