# IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo Qwen/Qwen2.5-Coder-32B-Instruct, desarrollada por IteraCompute. Se trata de un transformer denso de 64 capas orientado a generacion de codigo, con 32B de parametros en su version original y una ventana de contexto de 128K tokens. La cuantizacion reduce el checkpoint de 61,03 GiB en BF16 a 19,25 GiB, una compresion del 68,5 %, lo que permite servir el modelo en una sola GPU de 24-32 GB.

La relevancia de esta build radica en que habilita la inferencia de un modelo de 32B en hardware consumer de gama alta (RTX 5090 o RTX 4090) manteniendo una fidelidad de cuantizacion medida de 20,481 dB de SQNR medio. La cuantizacion emplea NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, preservando en BF16 nativo las capas sensibles: embeddings, lm_head, sesgos de atencion y normalizaciones RMSNorm.

El modelo mantiene la licencia Apache-2.0 del modelo base y esta pensado para despliegue con vLLM sobre arquitecturas NVIDIA Blackwell, aunque la informacion disponible no detalla el rendimiento en tareas de codigo tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2ForCausalLM), 64 capas, hidden_size=5120, intermediate_size=27648 |
| Parametros totales | 32B (modelo base); no se indica recuento exacto de la build cuantizada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16, group_size=16, escalas FP8-E4M3 por bloque |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.667 tensores), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-32B-Instruct, un transformer denso de 64 capas con hidden_size de 5120 e intermediate_size de 27648. Esta build cuantizada conserva la arquitectura intacta y aplica cuantizacion NVFP4 a las 448 proyecciones lineales densas, con un total de 16,35 GiB en pesos cuantizados, mientras que 2,90 GiB corresponden a capas preservadas en BF16 (embed_tokens y lm_head sin atar, sesgos QKV y 129 RMSNorms).

La cuantizacion utiliza NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, con weight_global_scale co-fusionado de forma identica en bits para los pares gate_proj/up_proj y q_proj/k_proj/v_proj. La fidelidad medida es de 20,481 dB de SQNR medio (minimo 20,41 dB) y un RMSE aproximado del 9,46 %. No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo en ingles, chino y multilingue.
- Razonamiento y resolucion de problemas de programacion (capacidades heredadas del modelo base Qwen2.5-Coder-32B-Instruct).
- Ventana de contexto de 128K tokens para manejo de repositorios y conversaciones largas.
- Modelo instruct, orientado a conversacion y seguimiento de instrucciones.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generacion de funciones gracias a su contexto de 128K tokens y su entrenamiento especifico en codigo.
- Revision de codigo en pipelines de CI/CD: la ventana de contexto permite analizar ficheros completos o diffs extensos y generar comentarios de revision.
- Generacion de tests unitarios: el modelo puede producir pruebas a partir de funciones existentes en proyectos de varios ficheros.
- Migracion y refactorizacion de codigo: con 128K tokens de contexto puede procesar modulos completos y proponer transformaciones entre lenguajes o frameworks.
- Servicio de inferencia en una sola GPU consumer: al ocupar 19,25 GiB, puede desplegarse en una RTX 5090 o RTX 4090 para entornos de desarrollo local o prototipado.
- Documentacion tecnica multilingue: soporte de ingles y chino permite generar y traducir documentacion tecnica entre ambos idiomas.
- Chat de soporte para desarrolladores: el modelo instruct puede responder preguntas tecnicas multi-turno sobre APIs y bibliotecas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad de cuantizacion: 20,481 dB de SQNR medio (minimo 20,41 dB) y RMSE aproximado del 9,46 % en las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,25 GiB de pesos (20,67 GB) mas overhead de KV cache y activaciones; el modelo base en BF16 ocupa 61,03 GiB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para soporte nativo NVFP4; tambien puede ejecutarse en una A100 de 80 GB.
- Cabe en GPU consumer: si, en una RTX 5090 de 32 GB o una RTX 4090 de 24 GB (con margen ajustado en esta ultima).
- Opciones de despliegue: vLLM (libreria declarada en el modelo); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | 128K | safetensors BF16 | Apache-2.0 | 61,03 GiB; requiere 1x 80 GB o 2x 48 GB |
| IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | 128K | safetensors NVFP4 | Apache-2.0 | 19,25 GiB; SQNR 20,481 dB; 1x 24-32 GB |
| IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4 | 32B | 128K | safetensors MXFP4 | Apache-2.0 | 18,34 GiB; SQNR 18,887 dB; compatible con Marlin y ROCm |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,46 % en proyecciones lineales); no se han publicado evaluaciones de calidad en tareas de codigo tras la cuantizacion.
- El soporte nativo de NVFP4 esta orientado a NVIDIA Blackwell; en arquitecturas anteriores puede requerir rutas de ejecucion alternativas no documentadas.
- En una RTX 4090 de 24 GB el margen de VRAM es estrecho una vez descontados los 19,25 GiB de pesos y el overhead de KV cache para contextos largos.
- Riesgo de alucinacion en generacion de codigo y APIs no verificadas, inherente al modelo base; no se documentan mitigaciones especificas.
- La informacion disponible no detalla sesgos conocidos del modelo base ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.
- No se documentan capacidades de tool calling ni modo de razonamiento, por lo que no debe asumirse su disponibilidad en produccion sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
