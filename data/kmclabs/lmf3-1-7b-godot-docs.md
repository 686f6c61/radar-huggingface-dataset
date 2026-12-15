# KMCLabs/LMF3-1.7B-Godot-Docs

## Resumen

LMF3-1.7B-Godot-Docs es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM3-1.7B-Base, publicado por KMCLabs bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) orientado, segun su nombre, a documentacion de Godot, el motor de videojuegos open source. El modelo se distribuye en formato safetensors con pesos en FP16 y es compatible con la libreria transformers y con text-generation-inference.

El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que, segun la model card, permitio entrenar "2x mas rapido". El modelo esta etiquetado unicamente para el idioma ingles (`en`) y su pipeline es text-generation. No se proporcionan en la informacion disponible datos sobre la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni resultados de evaluacion.

Su relevancia es limitada y muy especifica: se trata de un modelo pequeno de nicho, con cero descargas y cero "likes" en el momento de la consulta, pensado para asistencia sobre la documentacion de Godot. Para evaluarlo en produccion habria que verificar su calidad real, ya que no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/LFM3-1.7B-Base; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 (aprox. 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos FP16; no se listan cuantizaciones GGUF/4-bit) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, 16-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que es un ajuste fino de LiquidAI/LFM3-1.7B-Base, un modelo de la familia LFM3 de LiquidAI, y que el ajuste se realizo con Unsloth y TRL de Hugging Face, lo que segun la model card acelero el entrenamiento 2x. El resultado se exporto en FP16 (16-bit) en formato safetensors.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset de ajuste (presuntamente documentacion de Godot, por el nombre del modelo), ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para el entrenamiento.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Ajuste orientado a documentacion de Godot (por el nombre del modelo; no se detalla el alcance exacto).
- Compatibilidad con text-generation-inference y transformers.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion.

## Casos de uso

- Asistente de documentacion de Godot: el modelo puede responder preguntas sobre la API y guias de Godot en ingles, aprovechando su ajuste especifico sobre documentacion del motor.
- Autocompletado de codigo GDScript en editores: integrado via transformers o TGI, puede sugerir fragmentos de script basados en la documentacion de Godot.
- Chatbot de soporte para desarrolladores de Godot: conversaciones multi-turno en ingles sobre dudas tecnicas del motor, siempre que la ventana de contexto del modelo base sea suficiente (dato no disponible).
- Generacion de ejemplos de codigo y tutoriales: producir snippets y explicaciones a partir de la documentacion, util en foros o wikis.
- Integracion en pipelines de CI documental: validar o generar fragmentos de documentacion en ingles de forma automatica.
- Despliegue ligero en local: al ser un modelo de 1,7 B en FP16 (repo de 3,5 GB), puede ejecutarse en GPU de consumo para prototipos y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,5 GB solo para pesos, mas overhead de KV cache y activaciones (estimacion orientativa de 4-6 GB en funcion de la longitud de contexto, que no esta documentada).
- GPU recomendadas: no disponible en la informacion; por tamano, cabe en GPU de consumo como RTX 3060/4060 (8 GB) o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 6-8 GB o mas en FP16; en cuantizacion 4-bit cabria en GPUs de 4 GB (no se ofrecen pesos cuantizados en el repo).
- Opciones de despliegue: transformers, text-generation-inference (TGI) y, mediante conversion, llama.cpp/Ollama (no se proporcionan GGUF en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LMF3-1.7B-Godot-Docs (este) | 1,7 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B-Base | 1,7 B | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de ~1-2 B para documentacion/chat | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: inherente a modelos de 1,7 B ajustados sobre documentacion; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitacion de idioma: solo ingles (`en`); no se garantiza calidad en castellano.
- Longitud de contexto: no documentada, lo que dificulta planificar casos de uso con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base LiquidAI/LFM3-1.7B-Base, cuya licencia no se detalla en la informacion.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, sin benchmarks ni documentacion de dataset; debe validarse exhaustivamente antes de usarlo en produccion.
- El ajuste se realizo con Unsloth/TRL; no se documenta el procedimiento de evaluacion ni de mitigacion de olvido catastrofico respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/KMCLabs/LMF3-1.7B-Godot-Docs
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Unsloth: https://github.com/unslothai/unsloth
