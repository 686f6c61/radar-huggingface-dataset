# ggufvault/Arch-Router-1.5B-i1-GGUF

## Resumen

Arch-Router-1.5B es un modelo de 1,54 mil millones de parámetros especializado en enrutamiento de consultas y modelado de preferencias, desarrollado por Katanemo a partir de Qwen2.5-1.5B-Instruct. La ficha que nos ocupa no es el modelo original, sino la cuantización comunitaria i1-GGUF publicada por ggufvault, pensada para ejecutar el modelo en local con llama.cpp, Ollama, LM Studio o Jan.

Su función principal es decidir a qué modelo o ruta debe enviarse una petición dentro de un sistema multi-modelo: dado un prompt y un conjunto de rutas o dominios candidatos, el modelo devuelve la ruta más adecuada. Es relevante ahora porque las arquitecturas de enrutamiento entre LLM (baratos frente a caros, generalistas frente a especialistas) se han convertido en una pieza habitual de las plataformas de inferencia, y un modelo de 1,5B cuantizado a 3-4 bits permite hacer ese enrutamiento con muy poco coste de cómputo.

La arquitectura es un transformer causal denso de la familia Qwen2 (`Qwen2ForCausalLM`), con una ventana de contexto de 32.768 tokens, plantilla ChatML y soporte de etiquetas de tool calling. El repositorio ocupa 2,8 GB y ofrece pesos en formato GGUF con cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M calibradas con iMatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `Qwen2ForCausalLM` (familia Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF: IQ4_NL, IQ4_XS, IQ3_M; perfil tensor-protected (`sota_protect`, corpus `bartowski_v6`) con protección Q8_0 de salida y embeddings; los quants estáticos K (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repo aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (licencia no estándar; ver limitaciones) |
| Formato de pesos | GGUF (llama.cpp); repo original en safetensors |

**Metadatos adicionales:** plantilla de chat ChatML (copia de `katanemo/Arch-Router-1.5B`, 2.506 caracteres, compatible con `--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo en `generation_config.json`: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.1`; descargas 2.198; likes 0; creado el 2026-12-22 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2 para causal LM: transformer decoder-only con normalización RMSNorm, atención de cabezas agrupadas (GQA) propia de la serie Qwen2.5 y embeddings posicionales rotatorios, con 32.768 tokens de contexto máximo. La genealogía declarada es `Qwen/Qwen2.5-1.5B-Instruct` → `katanemo/Arch-Router-1.5B` → esta cuantización. El repo describe la tarea como *routing* y *preference* en un contexto conversacional, es decir, el modelo está afinado para clasificar y seleccionar entre rutas candidatas, no para generar respuestas largas de propósito general.

En cuanto al entrenamiento del modelo base no cuantizado, la model card de esta cuantización no aporta detalles sobre número de tokens, composición del dataset ni si hubo RLHF o DPO: **no disponible**. Lo que sí documenta es la calibración de la cuantización: corpus `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El propósito declarado es una mezcla estratificada de chat multi-turno, function calling, cadenas de razonamiento matemático y fragmentos de código. La cuantización usa iMatrix (algoritmo de importancia por tensor de llama.cpp) con protección de los tensores de salida y de embeddings a Q8_0.

## Capacidades

- Enrutamiento de consultas: dado un prompt y un conjunto de rutas o dominios definidos por el operador, selecciona la ruta adecuada. Es la capacidad central del modelo y el motivo de su nombre.
- Modelado de preferencias: etiquetado y comparación de preferencias, útil para evaluar respuestas o dirigir peticiones según criterios configurados.
- Generación de texto conversacional en inglés con plantilla ChatML.
- Soporte de tool calling y function calling mediante etiquetas XML `<tool_call>` y `<tool_response>` inyectadas en la plantilla Jinja2 embebida.
- Capacidades multilingües: limitadas al inglés según la model card; no hay evidencia de soporte robusto de otros idiomas.
- No se documentan capacidades de visión, audio, modo thinking explícito ni razonamiento de varios pasos autónomo; el modelo es pequeño (1,54B) y su función declarada es la clasificación de ruta.

## Casos de uso

- **Enrutamiento entre LLM en una plataforma de inferencia**: se expone al modelo una lista de rutas ("modelo barato", "modelo de razonamiento", "modelo de código", "modelo de visión") y el prompt del usuario; el modelo devuelve la ruta más probable. Al ser 1,54B cuantizado a 3-4 bits, la decisión cuesta mucho menos que una llamada a un modelo grande.
- **Ahorro de coste por enrutamiento jerárquico**: en un producto con varios modelos contratados, las peticiones triviales se dirigen a modelos pequeños y solo las complejas a los grandes. El modelo sirve como clasificador previo de carga baja que reduce el gasto medio por petición.
- **Gestión de flotas de agentes**: cada agente declarado como ruta con su descripción; el enrutador decide qué agente recibe la tarea. La ventana de 32K permite incluir descripciones detalladas de muchas rutas en el prompt.
- **Despliegue local y en el borde (edge)**: con cuantizaciones GGUF IQ3_M/IQ4_NL y 1,54B de parámetros, cabe en GPUs de consumo e incluso en hardware modesto mediante llama.cpp u Ollama, lo que permite ejecutar el enrutamiento sin enviar la consulta del usuario a un tercero.
- **Clasificación previa en pipelines de datos**: etiquetar grandes volúmenes de prompts por dominio o intención antes de entrenar o evaluar otros modelos; el coste por documento es bajo y el modelo cabe en una sola GPU.
- **Integración en LM Studio, Jan y Open WebUI**: los usuarios de escritorio pueden descargar el GGUF y configurar el modelo como clasificador de ruta o asistente conversacional breve dentro de interfaces que ya cargan GGUF con llama.cpp.
- **Prototipado de sistemas de preferencias**: el tag `preference` indica que el modelo puede usarse para tareas de comparación o selección de respuestas en prototipos de RLHF/DPO o de policies de selección de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni de accuracy de enrutamiento, ni del modelo original `katanemo/Arch-Router-1.5B`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: unos 1,0-1,1 GB para IQ3_M, aproximadamente 1,1-1,3 GB para IQ4_XS y 1,3-1,5 GB para IQ4_NL, considerando 1,54B de parámetros y los tensores de salida/embeddings protegidos a Q8_0. Hay que añadir la KV cache según el contexto usado (a 32K tokens, varios cientos de MB adicionales).
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3050 8GB, RTX 4060, RTX 4090 sobradamente). En el lado servidor, A100, H100 o L4 lo ejecutan con latencia mínima, pero el hardware es desproporcionado para este tamaño.
- **Consumer GPU**: sí cabe holgadamente, en RTX 3060/4060/4090, Apple Silicon con Metal (al menos 8 GB unificados) y, en configuraciones pequeñas, en CPU.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, en general, cualquier runtime de GGUF. La plantilla Jinja2 está embebida y es compatible con `--jinja`. El repo también declara compatibilidad con `transformers` y `endpoints_compatible`, aunque el formato disponible es GGUF.
- **Latencia y throughput estimados**: no hay datos publicados. Por tamaño (1,54B a 3-4 bits), la generación de los pocos tokens que requiere una decisión de ruta debería completarse en decenas de milisegundos en GPU de consumo; cualquier cifra concreta es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato/disponibilidad |
|---|---|---|---|---|---|
| Arch-Router-1.5B (esta ficha, cuantizacion GGUF) | 1,54B | 32.768 | Enrutamiento y preferencias | `other` | GGUF (IQ4_NL/IQ4_XS/IQ3_M) en este repo; K-quants en repo aparte |
| `katanemo/Arch-Router-1.5B` (original) | 1,54B | 32.768 | Enrutamiento y preferencias | `other` | Safetensors, `transformers` |
| `Qwen/Qwen2.5-1.5B-Instruct` (base de la genealogía) | 1,54B | 32.768 | Asistente generalista y tool calling | Qwen (Apache-2.0 para 1,5B según la serie Qwen2.5) | Safetensors; GGUF comunitario abundante |
| Routers genericos tipo RouteLLM / clasificadores BERT | No disponible en la informacion proporcionada | No disponible | Enrutamiento | No disponible | No disponible |

La diferencia relevante frente a Qwen2.5-1.5B-Instruct es el afinado específico para elegir rutas: un modelo generalista no devuelve de forma fiable un identificador de ruta a partir de una lista de descripciones, mientras que Arch-Router está diseñado para eso y para comparar preferencias. Frente a un clasificador BERT pequeño, Arch-Router gana en comprensión de instrucciones y longitud de contexto (32K) a costa de un tamaño mayor y de una licencia no estándar.

## Limitaciones y advertencias

- **Licencia `other`**: no es una licencia reconocible de uso libre; antes de usar el modelo en producción o en un producto comercial hay que consultar y respetar los términos del repo original `katanemo/Arch-Router-1.5B`. La cuantización hereda esa licencia.
- **Solo inglés**: la model card lista únicamente `en`; no hay garantía de calidad ni de formato correcto en castellano u otros idiomas.
- **Riesgo de alucinación en la salida de ruta**: al ser un modelo generativo y no un clasificador con softmax, puede devolver nombres de ruta inexistentes o formatos mal formados; es imprescindible validar la salida contra el catálogo de rutas y, en su caso, aplicar reintentos.
- **Modelo cuantizado**: las cuantizaciones IQ3_M e IQ4_XS pueden degradar ligeramente la precisión respecto al modelo original en tareas de decisión fina; si la precisión es crítica, usar IQ4_XS/IQ4_NL o los K-quants del repo aparte antes que IQ3_M.
- **Contexto largo y KV cache**: 32K tokens de ventana son suficientes para listas de rutas largas, pero la precisión de atención a descripciones muy extensas y la calidad en el extremo del contexto no están documentadas para esta cuantización.
- **Dataset de calibración no específico del dominio**: la calibración de la cuantización usa un corpus general mixto (chat, tool calling, GSM8K, código Python); no hay constancia de que se haya calibrado con datos de enrutamiento, lo que puede afectar a la fidelidad en prompts con listas de rutas.
- **Material de la model card incompleto**: el fragmento disponible de la plantilla Jinja2 está truncado; la copia embebida en el GGUF debe verificarse en tiempo de ejecución.
- **Sin datos de benchmarks ni de rendimiento**: no hay métricas publicadas de accuracy de enrutamiento, latencia o throughput; cualquier decisión de producción debe ir precedida de una evaluación propia.
- **Valores por defecto de muestreo**: `temperature=0.7` con `top_p=0.8` y `top_k=20` son los del modelo base conversacional; para una tarea de clasificación de ruta puede ser preferible bajar la temperatura.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Modelo de origen de la genealogia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Quants estáticos K-Q (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Assets de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
