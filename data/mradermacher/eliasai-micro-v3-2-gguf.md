# mradermacher/EliasAI-Micro-v3.2-GGUF

## Resumen

EliasAI-Micro-v3.2-GGUF es la versión cuantizada en formato GGUF del modelo EliasAI-Micro-v3.2, desarrollado originalmente por ETME-TECH y convertido a GGUF por mradermacher. Se trata de un modelo de aproximadamente 1.000 millones de parámetros (1.006.672.704 según los pesos en safetensors del modelo base), orientado a conversación, razonamiento, tool calling y despliegue en el borde (edge), con el alemán como único idioma declarado.

La relevancia de esta ficha radica en su tamaño reducido y su empaquetado en múltiples cuantizaciones GGUF que van desde 0,6 GB (Q2_K) hasta 2,1 GB (f16), lo que lo hace apto para hardware de consumo modesto y para entornos de inferencia local con llama.cpp u Ollama. El etiquetado incluye referencias a Qwen3.5, DPO y MCP, lo que sugiere una base derivada de la familia Qwen y un ajuste orientado a agentes y llamadas a herramientas.

No obstante, la información publicada es muy limitada: la model card del repositorio GGUF es una plantilla estándar de mradermacher centrada en las cuantizaciones, sin detalles sobre arquitectura, datos de entrenamiento, contexto o benchmarks. Todo dato no confirmado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas sugieren base Qwen3.5; sin confirmar) |
| Parametros totales | 1.006.672.704 (~1,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | alemán (de) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como librería declarada) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Las etiquetas del repositorio incluyen "qwen3.5", lo que apunta a una base derivada de la familia Qwen, y "dpo", que indica que el modelo base habría pasado por una fase de optimización por preferencias directas (DPO) tras el ajuste supervisado. También aparecen las etiquetas "tool-calling" y "mcp", coherentes con un entrenamiento orientado a invocación de herramientas y a integración con el Model Context Protocol.

El número de tokens de entrenamiento, la composición del dataset, la posible fase de RLHF y cualquier innovación técnica (atención lineal, decodificación especulativa, etc.) no están documentados en la información disponible. El repositorio GGUF es una conversión estática del modelo base ETME-TECH/EliasAI-Micro-v3.2, sin modificaciones de arquitectura más allá del proceso de cuantización.

## Capacidades

- Generación de texto conversacional en alemán, según las etiquetas "conversational" y "german".
- Razonamiento (etiqueta "reasoning"), presumiblemente con soporte de etiquetas think, aunque no se detalla su funcionamiento.
- Tool calling / function calling, con etiqueta explícita "tool-calling".
- Integración con MCP (Model Context Protocol), según la etiqueta "mcp".
- Orientación a despliegue en el borde (edge) y en entornos con recursos limitados.
- Capacidades multilingües: solo se declara alemán; no hay evidencia de otros idiomas.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá de la etiqueta de razonamiento.

## Casos de uso

- Asistente conversacional local en alemán: con cuantizaciones de 0,7-0,9 GB, el modelo puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp u Ollama, gestionando diálogos multi-turno de complejidad moderada.
- Agente de automatización con herramientas: la etiqueta tool-calling y MCP permite integrarlo en flujos donde el modelo decide invocar APIs, consultar bases de datos o ejecutar comandos, siempre que el contexto disponible lo permita.
- Atención al cliente en alemán para pymes: despliegue en servidores modestos o incluso en el borde, con coste de inferencia muy bajo y licencia Apache 2.0 que facilita el uso comercial.
- Preprocesamiento y clasificación de texto en pipelines: su tamaño reducido permite usarlo como primer filtro o enrutador en arquitecturas multi-modelo, reservando modelos mayores para tareas complejas.
- Prototipado rápido de aplicaciones de razonamiento: útil para validar flujos de agente y tool calling antes de escalar a modelos de mayor tamaño.
- Despliegue en dispositivos con restricciones de memoria: las variantes Q2_K y Q3_K caben en menos de 1 GB de RAM/VRAM, lo que permite ejecución en Raspberry Pi o entornos embebidos con llama.cpp.
- Experimentación académica con DPO y modelos pequeños en alemán: sirve como referencia para estudiar el comportamiento de modelos de ~1 B ajustados por preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7-1,0 GB para cuantizaciones Q4 (Q4_K_S 0,7 GB, Q4_K_M 0,8 GB); 0,6 GB para Q2_K/Q3_K_S; 1,2 GB para Q8_0; 2,1 GB para f16. Hay que añadir memoria para el contexto KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, etc.); también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el repositorio también declara compatibilidad con transformers.
- Latencia y throughput: no disponibles; por el tamaño (~1 B) se espera una velocidad alta en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EliasAI-Micro-v3.2-GGUF | ~1,0 B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen3-30B-A3B (referencia de familia, MoE) | 30 B totales / 3 B activos | no disponible en esta ficha | Apache 2.0 (según familia Qwen) | GGUF en HF |
| Modelos ~1 B de propósito general (p. ej. Qwen2.5-1.5B, Llama 3.2 1B) | 1-1,5 B | 32k-128k típicamente | Apache 2.0 / Llama | Amplia |

La comparación cuantitativa con alternativas no es posible porque no hay benchmarks publicados para este modelo. Frente a modelos de ~1 B de propósito general, su diferenciación declarada es el enfoque en alemán, tool calling y MCP, aunque sin datos de rendimiento que lo respalden.

## Limitaciones y advertencias

- Idiomas: solo se declara alemán; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar aplicaciones con documentos largos.
- Alucinación: al ser un modelo de ~1 B, la tasa de alucinación y la fiabilidad en razonamiento complejo serán previsiblemente limitadas; no hay evaluaciones publicadas.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ETME-TECH/EliasAI-Micro-v3.2, ya que la licencia del derivado GGUF no sustituye a la del original.
- Producción: la ausencia de benchmarks, de documentación de arquitectura y de datos de entrenamiento hace recomendable una evaluación propia antes de desplegarlo en entornos críticos.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente el rendimiento; para uso serio se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EliasAI-Micro-v3.2-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v3.2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/EliasAI-Micro-v3.2-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#EliasAI-Micro-v3.2-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
