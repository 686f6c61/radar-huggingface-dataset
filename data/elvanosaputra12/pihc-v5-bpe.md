# ElvanoSaputra12/pihc-v5-bpe

## Resumen
PIHC v5 BPE es un transformer autoregresivo de estilo GPT creado desde cero por ElvanoSaputra12, con 1.350.912 parametros (aproximadamente 1,35M) y entrenado en PyTorch. Es la evolucion de las iteraciones anteriores a nivel de caracter (PIHC v4 y v4.5) y anade un tokenizador Byte-Pair Encoding (BPE) propio, bloques con Pre-LayerNorm y activaciones GELU. Su objetivo es experimental y educativo: generar habla conversacional basica y estructurar respuestas sin depender de APIs externas.

Se distribuye como pesos PyTorch (`.pth`) con un tokenizador de 2.048 tokens, una longitud de contexto de 256 tokens y una dimension de embedding de 128, con 4 capas y 4 cabezas de atencion. Existen dos variantes: un modelo base preentrenado con TinyStories y un modelo fino ajustado para chat e instrucciones. Dado su tamano, no rechaza para recuperacion de hechos, matematicas ni razonamiento complejo, sino que se plantea como una pieza ligera dentro del ecosistema PIHC.

La relevancia actual es limitada pero pedagogica: permite inspeccionar una cadena completa de entrenamiento (tokenizacion BPE, preentrenamiento desde cero, ajuste fino de chat) y servir de escenario para probar decodificacion, cuantizacion y enrutamiento local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Custom Causal Transformer (GPT-style), 4 capas, 4 cabezas, head_size 32, GELU + Pre-LayerNorm |
| Parametros totales | 1.350.912 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens (block_size) |
| Tipos de cuantizacion | No disponible; pesos almacenados en PyTorch `pth` (tipicamente float32 o float16) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | `pihc_v5_chat.pth` y `pihc_v5_1.5m.pth`; tokenizador en `pihc_v5_tokenizer.json` |
| Dimension de embedding | 128 |
| Vocabulario | 2.048 tokens (ByteLevel BPE) |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal denso con embedding de tokens y de posiciones, 4 bloques con atencion multi-cabeza (4 cabezas de 32 dimensiones) y una capa feed-forward de 4x la dimension de embedding, con Pre-LayerNorm y GELU. El tokenizador es un ByteLevel BPE entrenado sobre aproximadamente 3,7 millones de tokens de texto de cuentos y conversacional.

El entrenamiento se realizo en tres fases: primero se entreno el tokenizador BPE; despues, preentrenamiento base desde cero durante 5.000 pasos (batch_size 32, lr 5e-4, AdamW) sobre un subconjunto de 15.000 ejemplos de `roneneldan/TinyStories`, con perdida de validacion que descendio de 7,77 a 2,63; por ultimo, ajuste fino de chat durante 1.500 pasos (lr 2e-4) sobre pares Q&A filtrados de `tatsu-lab/alpaca` y prompts de identidad PIHC, con <eos> como delimitador de turnos y perdida final de 1,26. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Generacion de texto autoregresiva en ingles con vocabulario BPE de 2.048 tokens.
- Conversacion basica de uno o pocos turnos cuando se usa la variante `pihc_v5_chat.pth`, con parada por token `<eos>`.
- Generacion de cuentos cortos y continuaciones narrativas cuando se usa la variante base entrenada con TinyStories.
- Estructura de formato de chat basada en prefijos tipo `User: ...\nPIHC: ...`.
- Inferencia ligera en PyTorch sin necesidad de infraestructura de servido.
- No hay indicacion de soporte de tool calling, function calling, agentes, modo de razonamiento (etiquetas think), vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Aprendizaje y ensenanza de transformers: permite desplegar un modelo completo en un cuaderno local para inspeccionar embedding, atencion causal, LayerNorm y perdida durante el entrenamiento desde cero.
- Experimentos de tokenizacion BPE: el archivo `pihc_v5_tokenizer.json` sirve para comparar merge rules de un vocabulario de 2.048 tokens frente a tokenizadores grandes en corpus pequenos.
- Generacion de cuentos infantiles sinteticos: el modelo base entrenado con TinyStories puede producir relatos cortos y simples para pruebas de datos sinteticos a baja escala.
- Simulacion de chatbots educativos: la variante de chat permite construir un asistente con respuestas muy limitadas para probar pipelines de prompt y deteccion de `<eos>`.
- Tests de cuantizacion e inferencia local: con aproximadamente 1,35M de parametros cabe en cualquier GPU consumer y en CPU, por lo que sirve como banco de pruebas para convertidores, formatos GGUF y benchmarks de latencia.
- Enrutamiento modular dentro del ecosistema PIHC: la model card lo plantea como pieza de un sistema multimodelo; puede encargarse de respuestas de identidad o tareas de generacion trivial antes de delegar en modelos mayores.
- Demostraciones didacticas en navegador o dispositivos edge con presupuesto minimo de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 0,1 GB con pesos en float32 y aun menor en cuantizacion de 8 o 4 bits; es irrelevante en la practica.
- GPU recomendadas: cualquier GPU NVIDIA o AMD, incluso modelos de gama integrada o antigua; funciona tambien en CPU.
- Cabe en GPU consumer: si, en la practica totalidad, incluidas GTX 1050, RTX 2060, RTX 3090, RTX 4090, Apple Silicon y Raspberry Pi con PyTorch.
- Opciones de despliegue: PyTorch nativo (script de la model card), exportacion a ONNX o conversion a GGUF para llama.cpp, y frameworks de servido ligeros; no hay soporte oficial en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de 1,35M parametros, la latencia dominante sera el coste de Python y del tokenizador mas que la computacion de la propia red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PIHC v5 BPE | 1,35M | 256 tokens | MIT | Hugging Face (PyTorch) |
| TinyStories (~1-10M) | variable | 256+ tokens | MIT/Apache segun autor | Hugging Face |
| Karpathy nanoGPT (ejemplos 10,6M) | 10,6M | 256 tokens | MIT | GitHub |
| GPT-2 small | 124M | 1.024 tokens | MIT | Hugging Face |

No se dispone de comparativas de rendimiento publicadas para PIHC v5 BPE; la tabla recoge solo datos estructurales y de licencia.

## Limitaciones y advertencias
- 1,35M de parametros implican una capacidad muy limitada de recuperacion de hechos; las respuestas factuales no son fiables.
- Riesgo alto de alucinacion en preguntas generales, matematicas y razonamiento de varios pasos.
- Lengua soportada: ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto muy corto (256 tokens), insuficiente para conversaciones multi-turno extensas o documentos largos.
- Sin tool calling, sin modo de razonamiento, sin vision ni audio.
- No se documentan evaluaciones de sesgos; el modelo hereda los sesgos de TinyStories y Alpaca, aunque a baja escala.
- Licencia MIT permite uso comercial, pero la model card lo restringe de hecho a propositos educativos y experimentales; conviene revisar los pesos antes de produccion.
- El repo no incluye libreria personalizada: el codigo de arquitectura documentado en la model card debe replicarse exactamente para cargar los `.pth`.
- Datos de benchmarks, latencia y cuantizacion no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/ElvanoSaputra12/pihc-v5-bpe
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- No se han encontrado paper, blog, repositorio ni demos adicionales en la informacion proporcionada.
