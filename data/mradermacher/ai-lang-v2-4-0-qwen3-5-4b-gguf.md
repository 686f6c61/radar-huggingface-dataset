# mradermacher/ai-lang-v2.4.0-qwen3.5-4b-GGUF

## Resumen

ai-lang-v2.4.0-qwen3.5-4b es un modelo de lenguaje de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) desarrollado por el usuario sanz7 y cuantizado a formato GGUF por mradermacher. Se trata de un ajuste fino del modelo base Qwen3.5-4B, orientado a lo que el autor denomina "razonamiento declarativo" (declarative reasoning), con tecnicas etiquetadas como oplora, zero-forgetting, hsrm y voi-routing, y vocacion de uso en entornos multi-agente. El modelo se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de dotar a un modelo compacto de 4B de capacidades de razonamiento estructurado y coordinacion multi-agente sin perder las capacidades originales del modelo base (de ahi la etiqueta "zero-forgetting"). Los tags de la model card apuntan a un entrenamiento sobre un corpus declarativo propio (sanz7/ai-lang-v2.4.0-declarative-corpus) combinado con datasets de matematicas como GSM8K, MATH-lighteval y SVAMP, lo que sugiere un enfasis en razonamiento matematico y resolucion de problemas.

La relevancia actual del modelo radica en su tamano compacto (4B), que lo hace desplegable en hardware de consumo, combinado con una licencia permisiva (Apache 2.0) y una amplia gama de cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB). Esto lo posiciona como candidato para prototipado rapido, despliegue en el borde y experimentacion con arquitecturas multi-agente sin requerir infraestructura de GPU de datacenter. La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que deriva de Qwen3.5-4B, un transformer de aproximadamente 4,3 mil millones de parametros. Los tags de la model card mencionan tecnicas como "oplora" (probablemente una variante de LoRA), "zero-forgetting" (preservacion de capacidades del modelo base durante el ajuste fino), "hsrm" y "voi-routing" (posiblemente relacionado con enrutamiento de valor de informacion en contextos multi-agente). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los identificadores listados.

El entrenamiento parece haberse realizado sobre el corpus declarativo propio del autor (sanz7/ai-lang-v2.4.0-declarative-corpus) combinado con datasets publicos de razonamiento matematico: openai/gsm8k, DigitalLearningGmbH/MATH-lighteval y ChilleD/SVAMP. No se confirma si hubo fases de RLHF o DPO, ni se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta "declarative-reasoning" sugiere un enfoque en el que el modelo articula su razonamiento de forma explicita y estructurada, aunque no se aportan detalles tecnicos sobre el mecanismo.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en Hugging Face).
- Razonamiento matematico y resolucion de problemas, evidenciado por el entrenamiento sobre GSM8K, MATH-lighteval y SVAMP.
- Razonamiento declarativo estructurado (tag "declarative-reasoning").
- Orientacion a entornos multi-agente (tag "multi-agent"), aunque no se detalla el mecanismo concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: limitadas a ingles y coreano segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de razonamiento matematico: el modelo se entreno sobre GSM8K, MATH-lighteval y SVAMP, por lo que es adecuado para construir asistentes de resolucion de problemas matematicos paso a paso en entornos de desarrollo y educacion.
- Despliegue en el borde y hardware de consumo: con cuantizaciones desde 2,1 GB (Q2_K) hasta 4,7 GB (Q8_0), puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada de datacenter, ideal para demos y pruebas locales.
- Experimentacion con sistemas multi-agente: la orientacion declarada a multi-agent y el enrutamiento (voi-routing) lo hacen candidato para prototipos de orquestacion de agentes donde varios modelos compactos colaboran en tareas de razonamiento.
- Asistentes conversacionales en ingles y coreano: al soportar ambos idiomas, sirve para chatbots de atencion al cliente o soporte tecnico en esos mercados, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Investigacion sobre preservacion de capacidades (zero-forgetting): util para estudiar tecnicas de ajuste fino que no degradan el modelo base, comparando el rendimiento del ajuste frente al Qwen3.5-4B original.
- Pipelines de generacion de codigo y texto en produccion ligera: al ser un modelo de 4B con licencia permisiva, puede integrarse en servicios de generacion de texto o documentacion tecnica donde el coste por inferencia y la latencia importan mas que el rendimiento puntero.
- Fine-tuning adicional: el formato GGUF y la licencia Apache 2.0 permiten usarlo como base para ajustes especificos de dominio en ingles o coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto):
  - Q2_K: aproximadamente 2,5-3 GB.
  - Q4_K_M: aproximadamente 3,5-4 GB.
  - Q8_0: aproximadamente 5-5,5 GB.
  - f16: aproximadamente 9-10 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4 y Q5; para f16 se recomienda 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, A10, L4).
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque esta ficha cubre la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ai-lang-v2.4.0-qwen3.5-4b (este) | 4,3B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste declarativo multi-agente sobre Qwen3.5-4B |
| Qwen3.5-4B (modelo base) | aproximadamente 4B | no disponible | no disponible en esta ficha | safetensors | Modelo original sin el ajuste declarativo |
| Qwen2.5-3B / Qwen2.5-7B | 3B / 7B | 32K (tipico en la familia Qwen2.5) | Apache 2.0 | GGUF, safetensors | Alternativas compactas de la misma familia con ecosistema amplio |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | GGUF, safetensors | Alternativa compacta con licencia mas restrictiva |

La comparacion directa con benchmarks no es posible porque no se han publicado resultados para este modelo. La principal ventaja frente a alternativas es la licencia Apache 2.0 combinada con el soporte de coreano y el enfoque declarativo; la principal desventaja es la ausencia de datos publicos de rendimiento y la escasa documentacion tecnica.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas, lo que dificulta evaluar si el ajuste mejora o degrada capacidades.
- Documentacion tecnica muy escasa: no se detallan arquitectura interna, contexto maximo, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), lo que complica la reproducibilidad.
- Idiomas limitados: solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: inherente a los modelos de 4B y agravado por la falta de evaluacion publica; no debe usarse en produccion critica sin validacion propia.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets publicos de matematicas y un corpus propio, puede heredar sesgos de esas fuentes.
- La etiqueta "zero-forgetting" es una afirmacion del autor sin verificacion independiente; conviene comprobar empiricamente que las capacidades del modelo base se preservan.
- Licencia Apache 2.0: permisiva para uso comercial, pero al ser un ajuste derivado de Qwen3.5-4B conviene verificar que la licencia del modelo base sea compatible (no confirmada en esta ficha).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema practicamente inexistente, sin comunidad que reporte problemas o mejoras.
- El repositorio GGUF ocupa 40,3 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/ai-lang-v2.4.0-qwen3.5-4b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/sanz7/ai-lang-v2.4.0-qwen3.5-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ai-lang-v2.4.0-qwen3.5-4b-GGUF
- Dataset declarativo: https://huggingface.co/datasets/sanz7/ai-lang-v2.4.0-declarative-corpus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Dataset SVAMP: https://huggingface.co/datasets/ChilleD/SVAMP
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
