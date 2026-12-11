# aouladbouchta/arabic-custom-qwen2.5-7b-gguf

## Resumen

arabic-custom-qwen2.5-7b-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba, desarrollado por el usuario aouladbouchta y orientado especificamente al idioma arabe. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 (7.615.616.512 parametros) y se ha adaptado mediante QLoRA en configuracion de 4 bits NF4, con rango r=16 y alpha=32, para mejorar el comportamiento conversacional en arabe. Se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M, pensado para inferencia local sin conexion a traves de Ollama y LM Studio.

La relevancia de este modelo reside en su enfoque practico: empaqueta un ajuste fino ligero sobre una base solida de 7B en un artefacto listo para ejecutar en hardware de consumo, con un comando de una sola linea mediante Ollama. No obstante, se trata de un modelo con escasa traccion publica (0 descargas y 0 likes en el momento de la consulta), sin benchmarks publicados ni documentacion tecnica detallada mas alla de la model card, por lo que debe evaluarse con cautela antes de usarlo en produccion.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque la ausencia de datos sobre el dataset de ajuste y sobre el rendimiento real en tareas arabes limita la capacidad de validar sus mejoras frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, pero el ajuste no lo especifica) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada); ajuste realizado con QLoRA 4-bit NF4 |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 4,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con atencion por grupos de consultas (GQA) y las innovaciones propias de la familia Qwen2.5 (RoPE, normalizacion RMSNorm, activacion SwiGLU). Sobre esta base se aplico un ajuste fino supervisado mediante QLoRA con cuantizacion 4-bit NF4, rango de adaptacion r=16 y factor de escala alpha=32. No se especifica el numero de tokens de entrenamiento, la composicion del dataset arabe utilizado ni si se aplicaron etapas de RLHF o DPO adicionales.

La unica innovacion documentada es el proceso de empaquetado: los pesos ajustados se consolidaron y se convirtieron a GGUF Q4_K_M para su distribucion via Ollama y LM Studio. La model card menciona un Modelfile con un system prompt personalizado, pero su contenido no se detalla. No hay informacion sobre tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en arabe, heredando la capacidad multilingue subyacente del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat, con soporte de conversaciones multi-turno.
- Generacion de codigo y matematicas (capacidad heredada del modelo base, aunque el ajuste se centra en arabe).
- Soporte potencial de tool calling y function calling, heredado de Qwen2.5, aunque no se documenta ni se garantiza tras el ajuste.
- Ejecucion local sin conexion mediante Ollama y LM Studio gracias al formato GGUF.
- Capacidad de definir un system prompt personalizado a traves del Modelfile de Ollama.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en arabe para atencion al cliente: el modelo puede gestionar dialogos multi-turno en arabe con un system prompt personalizado, desplegado localmente mediante Ollama sin dependencia de servicios en la nube.
- Traduccion y adaptacion de contenido al arabe: util para redactar o reformular textos en arabe en entornos con requisitos de privacidad, al ejecutarse en hardware local.
- Prototipado rapido de aplicaciones arabes: con un solo comando de Ollama, un desarrollador puede integrar un chatbot arabe en un prototipo sin infraestructura GPU dedicada.
- Procesamiento de documentos en arabe en entornos aislados (air-gapped): al funcionar sin conexion, encaja en organizaciones que no pueden enviar datos a APIs externas.
- Educacion y tutoria en arabe: generacion de explicaciones y respuestas a preguntas de estudiantes en arabe, con control del tono mediante system prompt.
- Evaluacion comparativa de ajustes finos: sirve como caso de estudio de QLoRA sobre Qwen2.5 para investigadores que analizan la eficacia del ajuste ligero en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB con la cuantizacion Q4_K_M publicada (repo de 4,7 GB), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas; una RTX 3060 de 12 GB, RTX 4060 Ti o RTX 4090 son suficientes. Para mayor throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp u Ollama, con mayor latencia.
- Opciones de despliegue: Ollama (soporte nativo documentado), LM Studio (documentado), llama.cpp (compatible con GGUF). vLLM y TGI no estan documentados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmark |
|---|---|---|---|---|---|---|
| arabic-custom-qwen2.5-7b-gguf | 7,6B | no disponible | arabe | Apache 2.0 | GGUF Q4_K_M | no disponible |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 tokens | multilingue (incluye arabe) | Apache 2.0 | safetensors, GGUF | benchmarks publicados por Qwen |
| Otros ajustes arabes de 7B | no disponible | no disponible | arabe | variable | variable | no disponible |

No se dispone de datos de rendimiento del ajuste que permitan una comparacion cuantitativa con alternativas; la comparacion con el modelo base se limita a parametros y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en tareas arabes.
- Sin documentacion del dataset de entrenamiento: se desconoce la composicion, el tamano y la calidad de los datos usados en el QLoRA, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinacion: inherente a los modelos de 7B, sin datos especificos de mitigacion en este ajuste.
- Cobertura idiomatica limitada: la model card declara unicamente arabe; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Unica cuantizacion disponible (Q4_K_M): no hay versiones en FP16, Q8_0 ni otras, lo que limita el ajuste fino de la relacion calidad/tamano.
- Escasa validacion comunitaria: 0 descargas y 0 likes, sin issues ni discusiones que permitan contrastar su comportamiento real.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de desplegarlo.
- La model card esta redactada principalmente en arabe, lo que puede dificultar la revision por parte de equipos no araboparlantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aouladbouchta/arabic-custom-qwen2.5-7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggerganov/llama.cpp
