# ggufvault/GameScaling-2B-S3-i1-GGUF

## Resumen

GameScaling-2B-S3-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo THUSI-Lab/GameScaling-2B-S3, publicada por ggufvault. El modelo base deriva de la linea Qwen/Qwen3.5-2B y se ha sometido a un entrenamiento continuado (continued pretraining) orientado a agentes de juego y agentes encarnados (embodied agents), con capacidad declarada de controlar teclado y raton. La arquitectura es Qwen3_5ForConditionalGeneration, con aproximadamente 2.390.384.448 parametros segun los metadatos del Hub (la model card indica 2,72B, cifra que conviene contrastar).

Esta variante concreta es una cuantizacion no lineal de tipo IQ4_XS generada con llama.cpp e iMatrix, con proteccion de tensores de salida y embeddings en Q8_0. El perfil de calibracion es "kaggle_27b_q8" con corpus de referencia bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y chain-of-thought). El resultado son ficheros listos para desplegarse localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que hace el modelo accesible en hardware de consumo.

Es relevante porque ocupa un nicho poco cubierto: modelos pequenos (2-3B) especializados en interaccion con entornos de juego y agentes encarnados, con plantilla de chat ChatML compatible con modo think y con soporte declarado de tool calling. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal image-text-to-text en el modelo base) |
| Parametros totales | 2.390.384.448 (~2,39B) segun metadatos del Hub; la model card declara 2,72B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal iMatrix, con tensores de salida/embedding protegidos en Q8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); plantilla ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base es Qwen3_5ForConditionalGeneration, la arquitectura multimodal de Qwen3.5-2B, orientada a tareas image-text-to-text y conversacionales. Sobre ella se ha aplicado un entrenamiento continuado especifico para GameScaling: agentes de juego, agentes encarnados y control de teclado y raton. La plantilla Jinja2 presente en el GGUF gestiona contenido multimodal (imagen y video) con los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y prepara la conversacion en formato ChatML compatible con modo think. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`.

Esta variante i1-GGUF no es un reentrenamiento, sino una cuantizacion. Se ha generado con llama.cpp usando cuantizacion no lineal IQ4_XS con iMatrix y proteccion de tensores Q8_0. La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este perfil busca preservar el rendimiento en conversacion multiturno, function calling, matematicas con cadena de pensamiento y fragmentos de codigo. La model card no detalla el numero de tokens de entrenamiento continuado, la composicion del dataset de CPT ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Reconocimiento de contenido multimodal en la plantilla (imagen y video), al heredar la arquitectura de Qwen3.5-2B.
- Modo de razonamiento think gestionado por la plantilla Jinja2 (etiquetas think).
- Orientacion especifica a agentes de juego y agentes encarnados: control de teclado y raton, toma de decisiones en entornos interactivos.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Compatible con inferencia local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Control de agentes en juegos 2D/3D: el modelo puede recibir observaciones del entorno (capturas convertidas a texto o descripciones de estado) y emitir acciones de teclado y raton, habilitando agentes autonomos en entornos tipo OmniGameArena.
- Automatizacion de pruebas de interfaz grafica: generar secuencias de eventos de teclado y raton para validar flujos de usuario en aplicaciones de escritorio o navegador.
- Asistente de chat ligero en produccion: desplegado en Ollama o llama.cpp con ChatML, maneja conversaciones multiturno con tool calling para consultar APIs internas.
- Generacion de codigo en pipelines de CI/CD: el modelo puede responder a peticiones de fragmentos de codigo y scripts de prueba, integrándose como paso de revision automatica en entornos donde no se puede llamar a un modelo en la nube.
- Trabajo con datos multimodales en local: al soportar imagenes en la plantilla, permite prototipar tareas de descripcion o clasificacion de capturas sin salir del entorno local.
- Investigacion en agentes encarnados: reproducir experimentos de interaccion agente-entorno con hardware de consumo, gracias a la cuantizacion IQ4_XS que reduce la huella de memoria.
- Ensayos de cuantizacion y evaluacion: comparar la calidad de IQ4_XS frente a Q4_K_M (disponible en el repo hermano) en tareas de chat y tool calling para calibrar el modelo antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. La model card menciona imagenes de demos del modelo base (combate en OmniGameArena) y referencia a las figuras de THUSI-Lab/GameScaling-2B-S3 pre-cuantizacion, pero sin cifras tabuladas.

## Requisitos de hardware

- VRAM estimada para IQ4_XS de ~2,39B: aproximadamente 1,5-2 GB para pesos, sumando overhead de contexto (~1-2 GB adicionales segun longitud).
- Cabe sobradamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, e incluso iGPU con 8 GB de memoria unificada.
- GPU profesionales (A100, H100) no son necesarias; se usarian solo en escenarios de alto throughput por lotes.
- Despliegue via llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repo indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la model card. Para un modelo de este tamano en IQ4_XS cabria esperar decenas de tokens/s en GPU de consumo, pero no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3 (esta variante IQ4_XS) | ~2,39B (metadatos) / 2,72B (card) | no disponible | Agentes de juego, teclado-raton, multimodal | Apache 2.0 | GGUF en Hub |
| ggufvault/GameScaling-2B-S3-GGUF | ~2,39B | no disponible | Idem, cuantizaciones K (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | GGUF en Hub |
| THUSI-Lab/GameScaling-2B-S3 (base) | ~2,39B | no disponible | Agentes de juego y encarnados | Apache 2.0 | Pesos originales en Hub |
| Qwen/Qwen3.5-2B | ~2B (linea base) | no disponible | Generalista multimodal | Apache 2.0 | Hub |

El diferencial de esta variante frente a pares reside en la cuantizacion IQ4_XS con iMatrix y proteccion Q8_0, que prioriza calidad en chat, tool calling y matematicas frente a cuantizaciones K estaticas del mismo repo hermano.

## Limitaciones y advertencias

- Solo soportado en ingles segun metadatos; el rendimiento fuera de ese idioma no esta garantizado.
- Discrepancia de parametros entre la model card (2,72B) y los metadatos del Hub (~2,39B); conviene verificar antes de dimensionar infraestructura.
- La cuantizacion IQ4_XS introduce perdida frente al modelo en FP16; en tareas sensibles (tool calling estricto, matematicas complejas) la precision puede degradarse.
- La model card no documenta la longitud de contexto ni los datos de entrenamiento continuado, lo que limita la evaluacion de riesgos de sesgo.
- Al ser un modelo especializado en agentes encarnados y juegos, puede tener un rendimiento desigualmente bajo en tareas generales frente al Qwen3.5-2B sin CPT.
- El modelo base ejecuta continued pretraining sin detallar RLHF/DPO; no hay garantias de alineacion conversacional robusta.
- Aunque la licencia Apache 2.0 cubre uso comercial, es responsabilidad del usuario verificar las licencias de los datasets de calibracion (OpenHermes, gsm8k, etc.) en usos derivados.
- No se han publicado benchmarks numericos que permitan afirmar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Linea original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio hermano con cuantizaciones K: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Adecuera de THUSI-Lab (assets de demos): https://github.com/THUSI-Lab/GameScaling
- Activos de marca GGUFVault: https://huggingface.co/datasets/ggufvault/brand-assets
