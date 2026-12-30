# cyankiwi/NemoChonk-Nano-95B-A7B-Preview-QAT

## Resumen

NemoChonk-Nano-95B-A7B-Preview-QAT es una cuantizacion QAT (quantization-aware training) del modelo Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95,2B de parametros totales y 6,7B activos desarrollado por Mistral AI junto con NVIDIA a traves del consorcio Nemotron Coalition. El checkpoint original se publica bajo el identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`; la version aqui descrita la distribuye el usuario `cyankiwi` bajo su propia licencia comunitaria.

Resuelve el problema de servir un modelo de categoria frontera con coste de inferencia reducido: con solo 6,7B de parametros activos por token, entra en una sola GPU H100 o H200 y admite una ventana de contexto de 1 millon de tokens. Ademas es multimodal (entrada de texto e imagen, salida de texto) y ofrece esfuerzo de razonamiento configurable por peticion (low, high, max).

Su relevancia actual radica en combinar un formato de cuantizacion agresivo con entrenamiento consciente de cuantizacion: pesos asimetricos mixtos INT2/3/4/6 con transformadas QuIP (Hadamard en bloque diagonal) comprimidos en un repo de 45,92 GB, aproximadamente la mitad del checkpoint FP8/MXFP4 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y MoE latente (familia Mistral 5); no disponible la proporcion exacta de capas densas frente a MoE |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (la configuracion de vLLM de ejemplo limita a 262.144 tokens) |
| Tipos de cuantizacion | QAT con compressed-tensors QuIP (transformada de Hadamard en bloque diagonal) y pesos asimetricos mixtos INT2/3/4/6; el modelo base usa MXFP4 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | cyankiwi-community-model-license-1.0 (modelo base bajo Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | Safetensors con formato compressed-tensors QuIP; repo de 45,92 GB (46,0 GB en Hugging Face) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Mistral 5 y combina atencion lineal con proyecciones MoE latentes. Al ser un modelo MoE, solo se activan 6,7B de los 95,2B de parametros por token, lo que permite alto rendimiento en una unica GPU. El tokenizador es `n4-v6` con un vocabulario de aproximadamente 262.000 tokens. El checkpoint base se pretreno conjuntamente por Mistral AI y NVIDIA en el marco del Nemotron Coalition, y soporta entrada de texto e imagen con salida de texto.

Sobre el checkpoint base, cyankiwi ha aplicado entrenamiento consciente de cuantizacion (QAT) mediante compressed-tensors QuIP con transformadas de Hadamard en bloque diagonal. Esto habilita un esquema de precision mixta asimetrica INT2/3/4/6 en los expertos MoE, calibrado con el conjunto `cyankiwi/calibration-medium`. El soporte de estas transformadas y de las proyecciones MoE latentes para Mistral 5 no existe en vLLM upstream: requiere la rama `nemochonk-qat` del fork `cyankiwi/vllm`. No se dispone de informacion detallada sobre volumen de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max; por defecto high) para intercambiar latencia y precision por peticion.
- Comprension de imagenes: entrada multimodal texto e imagen, salida en texto.
- Codigo y matematicas: no se aportan benchmarks especificos en la informacion disponible.
- Tool calling y function calling: soporte mediante `--enable-auto-tool-choice` y `--tool-call-parser mistral` en vLLM.
- Uso agentico: ventana de 1M tokens pensada para sesiones agenticas extendidas y documentos largos.
- Multilingue amplio: mas de 40 idiomas listados, incluidos espanol, catalan-adyacentes como el gallego no confirmado, arabe, hindi, tailandes, coreano, japones, ruso y chino.
- Decodificacion especulativa con MTP (multi-token prediction), configurable en vLLM con `num_speculative_tokens: 3`.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Analisis de documentos extensos: contratos, expedientes o informes de cientos de miles de tokens caben en la ventana de 1M, con coste de inferencia bajo al activar solo 6,7B de parametros.
- Atencion al cliente automatizada multilingue: cubre mas de 40 idiomas en un unico modelo, lo que simplifica despliegues en mercados europeos, arabes y asiaticos sin modelos por idioma.
- Agentes de larga duracion: sesiones de tool calling multi-paso con historial largo, apoyadas en el parser de herramientas de Mistral y la decodificacion especulativa MTP para reducir latencia.
- Revision de codigo y asistencia de desarrollo: integracion en pipelines de CI/CD mediante la API compatible de vLLM, con seleccion de esfuerzo de razonamiento alto para tareas complejas y bajo para tareas triviales.
- Procesamiento de imagenes con salida estructurada: extraccion de informacion de capturas, diagramas o formularios y generacion de salida JSON mediante function calling.
- Despliegue en una unica GPU: para equipos con un H100 o H200 que necesitan capacidad de modelo frontera sin infraestructura multi-GPU; el checkpoint QAT de 45,92 GB reduce requisitos de memoria frente a FP8.
- Extraccion de informacion de formularios y facturas: entrada imagen mas texto, salida a texto o JSON mediante function calling.
- Traduccion y resumen entre idiomas minoritarios presentes en la lista, aprovechando el vocabulario de 262k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint QAT ocupa 45,92 GB en disco; con pesos INT2/3/4/6 y espacio de trabajo KV para contexto largo, se recomienda una GPU con al menos 80 GB (H100) o 141 GB (H200) para servir el contexto completo.
- GPU recomendadas segun la documentacion del modelo base: 1x H100 o 1x H200 en precision FP8; la version QAT esta pensada para servir en una unica GPU.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 (24 GB) u otras tarjetas de consumo; por el tamano del repo (45,92 GB) es previsible que no quepa en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM con la rama `nemochonk-qat` del fork `cyankiwi/vllm` (no compatible con vLLM upstream); no se documenta soporte para llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: soportada con MTP y 3 tokens especulativos mediante `--speculative-config`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (`mistralai/`) |
| NemoChonk-Nano-95B-A7B-Preview-QAT (este) | 95,2B / 6,7B | 1M tokens | cyankiwi-community-model-license-1.0 | Hugging Face (`cyankiwi/`), repo de 45,92 GB |
| Alternativas de otros desarrolladores | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `cyankiwi-community-model-license-1.0` es distinta de la del modelo base (Mistral 5 Ecosystem Open-Weight License); hay que revisar ambos textos antes de cualquier uso comercial.
- El checkpoint no funciona en vLLM upstream: exige el fork `cyankiwi/vllm` rama `nemochonk-qat`, con soporte anadido para atencion lineal, proyecciones MoE latentes y transformadas de Hadamard en expertos de 2 a 8 bits. Esto implica dependencia de una rama mantenida por un tercero.
- La cuantizacion INT2/3/4/6 introduce perdida de precision frente al modelo base en MXFP4; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado en tareas con contexto muy largo (1M tokens) donde la recuperacion de informacion intermedia puede fallar.
- El modelo esta marcado como Preview por el autor original; el comportamiento y la API pueden cambiar en versiones posteriores.
- No hay datos publicados de sesgos, evaluaciones de seguridad ni rendimiento por idioma.
- Al ser un modelo multimodal de entrada imagen y texto, no debe asumirse capacidad de generacion de imagenes.
- El calibrado QAT se realizo con un conjunto concreto (`cyankiwi/calibration-medium`); dominios muy alejados de esa distribucion pueden degradar mas la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/NemoChonk-Nano-95B-A7B-Preview-QAT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del checkpoint: https://huggingface.co/cyankiwi/NemoChonk-Nano-95B-A7B-Preview-QAT/blob/main/LICENSE
- Repositorio de calibracion: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Fork de vLLM (rama nemochonk-qat): https://github.com/cyankiwi/vllm/tree/nemochonk-qat
- Commit base de vLLM upstream: https://github.com/vllm-project/vllm/commit/172f93ab8f461ce534e14dac5becb8abc41705a0
- Sitio web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Organizacion en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X: https://x.com/cyankiwi_ai
- Reddit: https://www.reddit.com/r/cyankiwi/
