# joeblowma/Qwopus3.5-9B-Coder-MTP-GGUF

## Resumen

Qwopus3.5-9B-Coder-MTP-GGUF es un conjunto de cuantizaciones GGUF de tipo IQ4_XS publicadas por el usuario joeblowma sobre el modelo Qwopus3.5-9B-Coder, un derivado afinado de la familia Qwen3.5 orientado a generacion de codigo, razonamiento y uso de herramientas. El repo no contiene pesos originales en precision completa, sino siete variantes experimentales (V1 a V7, con V4 y V5 sin GGUF publicados) que exploran distintas asignaciones de bits por tensor, manteniendo las cabezas MTP (multi-token prediction) en precisiones altas para preservar la decodificacion especulativa.

La relevancia de esta publicacion es practica: demuestra que un modelo de 9.197.093.888 parametros puede servirse con 98.304 tokens de contexto en aproximadamente 6 GB de VRAM usando llama.cpp con cuantizacion KVarN, alcanzando unos 60 tokens por segundo iniciales en una RTX 4060 bajo Windows 11. Es, por tanto, una ficha orientada a despliegue en hardware de consumo mas que a investigacion de arquitectura.

El modelo base es multimodal (pipeline image-text-to-text), con soporte declarado de ingles, chino, coreano, ruso, japones y espanol, licencia Apache 2.0 y etiquetas que indican modo de razonamiento con cadena de pensamiento, agentes y function calling. La ficha siguiente describe tanto el modelo subyacente como las particularidades de estas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5, con cabezas MTP (multi-token prediction) para decodificacion especulativa; variante multimodal con proyector de vision (mmproj) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 98.304 tokens (segun el autor de la cuantizacion; requiere YaRN por encima de 32K) |
| Tipos de cuantizacion | IQ4_XS con imatrix de mradermacher; capas MTP en BF16 (V1), Q5_K (V2), mixtas IQ4_S/Q5_K (V3), y V6/V7 con asignacion empirica por curtosis; ficheros de ~4,99 a ~5,29 GiB |
| Idiomas soportados | en, zh, ko, ru, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 29,3 GB con multiples variantes y ficheros mmproj |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5 y de la presencia de cabezas MTP, que permiten predecir varios tokens por paso y alimentar decodificacion especulativa. El pipeline declarado es image-text-to-text, con un proyector multimodal distribuido como fichero mmproj espejado del repo de mradermacher. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base Jackrong/Qwopus3.5-9B-Coder.

La innovacion tecnica de esta publicacion es la cuantizacion selectiva: el autor mantiene las capas MTP en BF16 o precisiones superiores para no degradar la tasa de aceptacion de la decodificacion especulativa, y en V6 introduce una seleccion empirica de capas basada en curtosis para decidir que tensores no deben reducirse. Segun el autor, la aceptacion de predicciones se mantiene por encima del 60 % en tareas de codigo, y las versiones Flash del modelo base son notablemente rapidas con este build.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, con etiquetas think para razonamiento explicito.
- Razonamiento multi-paso y cadena de pensamiento, segun las etiquetas reasoning y chain-of-thought.
- Tool calling y function calling, con soporte declarado para integracion en agentes.
- Capacidades multimodales de imagen a texto mediante el proyector mmproj.
- Decodificacion especulativa nativa gracias a las cabezas MTP conservadas en la cuantizacion.
- Soporte multilingue en ingles, chino, coreano, ruso, japones y espanol.
- Compatibilidad con endpoints y con text-generation-inference y transformers segun las etiquetas del repo.

## Casos de uso

- Asistente de codigo en local: con ~5,2 GiB de pesos IQ4_XS y 98K de contexto, puede ejecutarse en una GPU de 8 GB para autocompletado, refactorizacion y explicacion de codigo sin enviar codigo propietario a la nube.
- Agente de terminal con tool calling: el soporte de function calling y de razonamiento multi-paso permite encadenar llamadas a herramientas (shell, git, linters) en flujos de automatizacion de tareas de desarrollo.
- Revision de pull requests: la ventana de 98K tokens admite diff completos y contexto de repositorio, y el modo de razonamiento ayuda a justificar hallazgos.
- Generacion de tests y documentacion: el modelo puede producir pruebas unitarias y docstrings a partir de fragmentos de codigo, con latencia de ~60 t/s en una RTX 4060.
- Analisis de capturas y diagramas: al ser image-text-to-text, puede interpretar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y traducirlos a texto o codigo.
- Atencion a desarrolladores multilingue: cubre consultas en espanol, ingles, chino, japones, coreano y ruso, util para equipos distribuidos.
- Prototipado en portatiles con GPU de consumo: sirve como backend local para plugins de IDE o scripts de CI que no pueden depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son de inferencia: aproximadamente 60 tokens por segundo iniciales en una RTX 4060 con Windows 11, 98.304 tokens de contexto en unos 6 GB de VRAM con KVarN, y una tasa de aceptacion de predicciones MTP superior al 60 % en tareas de codigo.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para el modelo cuantizado con contexto completo de 98K usando KVarN; los ficheros IQ4_XS pesan entre 4,99 y 5,29 GiB, a los que se suma la cache KV.
- GPU recomendadas: RTX 4060 (validada por el autor), RTX 3060 12 GB, RTX 4070/4080; para despliegue en servidor, A100 o H100 si se busca throughput alto con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas; el autor advierte que la variante V5 no cabe comodamente en su GPU de 8 GB por consumir espacio de contexto.
- Opciones de despliegue: llama.cpp (herramienta de referencia para estos GGUF), Ollama y otros frontends compatibles con GGUF; el pipeline tambien declara compatibilidad con text-generation-inference y transformers.
- Latencia y throughput: ~60 t/s iniciales en RTX 4060; no hay datos publicados para otras GPU.
- Nota: por encima de 32K de contexto es necesario activar YaRN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Coder-MTP-GGUF (esta ficha) | 9,2B | 98.304 | Apache 2.0 | GGUF | Cuantizacion IQ4_XS con MTP preservado; ~6 GB VRAM |
| Qwopus3.5-9B-Coder (base) | 9,2B | no disponible | Apache 2.0 | safetensors | Pesos completos del modelo afinado |
| Qwopus3.5-9B-Coder-GGUF (mradermacher) | 9,2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estandar y mmproj de origen |
| Qwopus3.5-9B-Coder-i1-GGUF (mradermacher) | 9,2B | no disponible | Apache 2.0 | GGUF | Imatrix utilizada por esta publicacion |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay benchmarks publicados para estas cuantizaciones; el rendimiento real en tareas de codigo y razonamiento no esta verificado de forma independiente.
- La cuantizacion IQ4_XS introduce perdida de precision; las variantes V2, V3 y V6 modifican la asignacion de bits por tensor y pueden comportarse de forma distinta entre si.
- El contexto de 98K requiere YaRN por encima de 32K y consume VRAM adicional; en GPUs de 8 GB el margen es ajustado.
- Las cabezas MTP solo aportan velocidad si el runtime soporta decodificacion especulativa; en caso contrario se desperdicia parte del espacio ocupado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en explicaciones de APIs o dependencias poco conocidas.
- Sesgos no documentados en la informacion disponible; deben evaluarse en el modelo base.
- El soporte de espanol esta declarado pero no se aportan metricas de calidad por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales.
- El repo mezcla varias versiones experimentales; es necesario elegir explicitamente el fichero GGUF y el mmproj correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joeblowma/Qwopus3.5-9B-Coder-MTP-GGUF
- Modelo base principal: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Modelo base Flash: https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo base Flash v2: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Imatrix de referencia: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-i1-GGUF
- GGUF y mmproj de referencia: https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUFY: https://github.com/qskousen/ggufy
