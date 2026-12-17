# FastFlowLM/Llama-3.2-3B-NPU2

## Resumen

FastFlowLM/Llama-3.2-3B-NPU2 es una variante optimizada del modelo Llama 3.2 3B Instruct de Meta AI, publicada por FastFlowLM y orientada específicamente a la inferencia sobre la NPU integrada en procesadores AMD Ryzen AI de arquitectura XDNA2. El repositorio conserva la arquitectura y los pesos del modelo base (3.000 millones de parámetros, transformer denso, contexto de 128.000 tokens en la versión original de Meta) y añade optimizaciones de cuantización, ajuste de bajo nivel y mejoras de runtime para ejecutar el modelo en la NPU en lugar de en CPU o GPU.

El modelo resuelve el problema de ejecutar un LLM conversacional de tamaño medio en hardware de PC sin depender de una GPU dedicada, aprovechando la NPU de los Ryzen AI para reducir consumo energético y liberar la CPU. Es relevante porque el ecosistema de inferencia en NPU para Windows y Linux está en expansión y este tipo de repositorios facilita el despliegue local de modelos de 3B con calidad de instrucción.

El repositorio ocupa 5,6 GB, tiene 2.477 descargas y 1 like, y se distribuye bajo la licencia Llama 3.2 Community License. No incluye los pesos originales de Meta: el usuario debe obtenerlos directamente del repositorio oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en detalle; la model card menciona "potenciales optimizaciones via cuantizacion" |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | no disponible (el repo ocupa 5,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 3B Instruct de Meta: un transformer denso con 3.000 millones de parámetros, entrenado originalmente por Meta con datos multilingües (aunque la model card declara únicamente inglés como idioma soportado en esta variante) y sometido a un proceso de instrucción y alineación (RLHF/DPO) del que no se dan detalles en la información disponible.

FastFlowLM no documenta en la model card si ha realizado fine-tuning adicional ni qué datos ha utilizado; indica que "preserva la arquitectura y los pesos originales, con potenciales optimizaciones via cuantizacion, ajuste de bajo nivel o mejoras de runtime adaptadas para NPUs usando FastFlowLM". La innovación principal es, por tanto, la adaptación al runtime de NPU XDNA2 de AMD Ryzen AI, no un cambio arquitectónico. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo Instruct de Meta.
- Razonamiento y respuesta a instrucciones de propósito general.
- Generación de código y matemáticas básicas (capacidades del modelo base, no verificadas específicamente en esta variante).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct lo soporta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: ejecución en NPU AMD Ryzen AI XDNA2 mediante el runtime FastFlowLM.
- No se menciona soporte de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Experimentación local en portátiles con AMD Ryzen AI: ejecutar un LLM de 3B en la NPU permite probar asistentes conversacionales sin GPU dedicada, con menor consumo energético que la CPU.
- Prototipado académico de inferencia en NPU: investigadores que estudian el rendimiento de LLMs en aceleradores integrados pueden usar este repositorio como punto de partida reproducible.
- Asistentes de escritorio offline: el modelo puede integrarse en aplicaciones de escritorio para Windows que requieran generación de texto sin conexión a internet, aprovechando la NPU para no bloquear la CPU.
- Generación de borradores y resúmenes en herramientas de productividad: tareas de texto corto y medio donde la latencia de la NPU es suficiente y no se requiere un modelo mayor.
- Educación y demostraciones: mostrar el funcionamiento de un transformer de 3B en hardware de consumo con arquitectura XDNA2.
- Evaluación comparativa de runtimes: comparar el rendimiento de FastFlowLM en NPU frente a llama.cpp o vLLM en CPU/GPU para el mismo modelo base.
- No se recomienda su uso en productos comerciales ni sistemas en producción sin cumplir los términos de la licencia de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está diseñado para ejecutarse en la NPU XDNA2, no en GPU; el repositorio ocupa 5,6 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: no aplica; el destino es la NPU integrada en procesadores AMD Ryzen AI con arquitectura XDNA2.
- Cabe en consumer GPU: sí, el modelo base de 3B cabe en GPUs de consumo (por ejemplo, RTX 3060 o superiores con cuantización), pero esta variante está optimizada para NPU.
- Opciones de despliegue: runtime FastFlowLM sobre NPU AMD Ryzen AI XDNA2. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FastFlowLM/Llama-3.2-3B-NPU2 | 3B | no disponible (base: 128k) | Llama 3.2 Community License | Hugging Face, requiere pesos de Meta |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face oficial de Meta |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2B | 8.192 tokens | Gemma Terms of Use | Hugging Face |

La principal diferencia frente al modelo base de Meta es la optimización para NPU XDNA2 y el runtime FastFlowLM; frente a Qwen2.5-3B o Gemma 2 2B, la licencia de Llama 3.2 es más restrictiva para uso comercial y el soporte multilingüe es menor en esta variante (solo inglés declarado).

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte de posible contenido sesgado, heredado del modelo base.
- Riesgo de alucinación: explícitamente señalado en la model card.
- Conocimiento congelado: el conocimiento está limitado a la fecha de corte del entrenamiento del modelo base.
- Limitación de idioma: solo inglés declarado; no se garantiza rendimiento en castellano ni otros idiomas.
- Restricción de licencia: la Llama 3.2 Community License prohíbe el uso comercial sin permiso expreso de Meta; la redistribución debe seguir las directrices de Meta y se exige atribución.
- El repositorio no contiene los pesos originales de Meta; el usuario debe obtenerlos del repositorio oficial.
- Uso previsto limitado a experimentación en dispositivo, inferencia local e investigación académica; no se recomienda en productos comerciales, sistemas en producción ni tareas críticas sin evaluación y cumplimiento de licencia.
- No evaluado para aplicaciones de alto riesgo ni en tiempo real.
- Dependencia de hardware específico: solo funciona en NPU AMD Ryzen AI XDNA2 con el runtime FastFlowLM; no es portable a otras plataformas sin conversión.
- No hay información sobre cuantización exacta, latencia ni benchmarks, lo que dificulta estimar su rendimiento real en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/Llama-3.2-3B-NPU2
- Modelo base en Hugging Face: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Página oficial de Llama: https://ai.meta.com/llama/
- Repositorio de pesos de Meta: https://huggingface.co/meta-llama
