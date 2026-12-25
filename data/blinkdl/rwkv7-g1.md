# BlinkDL/rwkv7-g1

## Resumen
RWKV7-G1, tambien conocido como "GooseOne", es un modelo de lenguaje causal de tipo RNN puro desarrollado por BlinkDL. A diferencia de los transformers clasicos, emplea la arquitectura RWKV-7, que combina la eficiencia de inferencia de las redes recurrentes con la capacidad de entrenamiento paralelo de los transformers, manteniendo un coste de memoria y latencia constante independientemente de la longitud de la secuencia. Esta publicacion corresponde a modelos base preentrenados con datos web, codigo y sinteticos, ademas de datos de instrucciones, chat y razonamiento, pensados para postentrenamiento y ajuste fino.

El modelo se distribuye en varios tamanos (0.1B, 0.4B, 1.5B, 2.9B y superiores, segun la model card) bajo licencia Apache 2.0, con soporte para doce idiomas, incluido el espanol. Su relevancia actual radica en que ofrece una alternativa de inferencia con coste constante en memoria y velocidad, lo que lo hace especialmente atractivo para despliegues en movil, escritorio y entornos con requisitos estrictos de latencia. El repositorio de Hugging Face ocupa 821 GB e incluye pesos en safetensors, con conversiones a GGUF disponibles en repositorios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN puro con atencion lineal, no transformer) |
| Parametros totales | No disponible en la model card (variantes citadas: 0.1B, 0.4B, 1.5B, 2.9B y superiores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en repositorios externos), fp16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), GGUF (conversiones externas) |

## Arquitectura y entrenamiento
RWKV-7 es una arquitectura de red neuronal recurrente pura disenada para obtener el entrenamiento paralelo propio de los transformers durante el preentrenamiento, pero con inferencia secuencial de coste constante en memoria y tiempo. La model card menciona que la variante rwkv7a incorpora DeepEmbed. El modelo se entrena con datos de las colecciones fineweb-edu, DCLM baseline, SlimPajama-627B, The Pile, StarCoderData y OSCAR-2301, cubriendo texto web, codigo y corpus multilingues. Los modelos G1 son base, preentrenados con datos web, codigo y sinteticos, ademas de datos de instrucciones, chat y razonamiento, por lo que estan orientados a postentrenamiento y ajuste fino.

La model card destaca la eficiencia de inferencia: con la libreria Albatross, un RWKV-7 de 7.2B en fp16 alcanza mas de 145 tokens por segundo en decodificacion con tamano de lote 1 sobre una RTX 5090, y mas de 10.250 tokens por segundo con tamano de lote 960, manteniendo velocidad y VRAM constantes. Tambien se reportan 11.289 tokens por segundo en prefill con lote 1 sobre la misma GPU. El modelo soporta modos de razonamiento mediante etiquetas think, plantillas de function calling y prompts de relleno intermedio (FIM) con el token especial "✿" para tareas de codigo y texto.

## Capacidades
- Generacion de texto causal en doce idiomas, incluido el espanol.
- Razonamiento con modo think activable mediante plantillas especificas (etiquetas think).
- Generacion de codigo y soporte de relleno intermedio (FIM) para completado de codigo.
- Function calling y tool calling mediante plantillas JSON documentadas en la model card.
- Flujos agenticos multi-paso con soporte de llamadas a herramientas y respuestas de herramienta.
- Inferencia con coste constante en memoria y velocidad, independiente de la longitud de la secuencia.
- Despliegue en movil y escritorio mediante RWKV Chat y rwkv-mobile.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantillas de chat documentadas y function calling para consultar sistemas externos, con coste de memoria constante que simplifica el despliegue en produccion.
- Generacion de codigo en produccion: el soporte de FIM con el token "✿" permite integrarlo en editores y pipelines de completado de codigo, y el tool calling facilita su conexion con herramientas de CI/CD.
- Agentes autonomos multi-paso: las plantillas de agente y function calling documentadas permiten construir flujos con llamadas a herramientas y respuestas estructuradas en JSON.
- Asistentes locales en movil y escritorio: RWKV Chat y rwkv-mobile ofrecen inferencia local en dispositivos, aprovechando el coste constante de memoria de la arquitectura RNN.
- Razonamiento en tareas dificiles: el modo think (con variantes "think a bit" y "think a lot") permite activar cadenas de razonamiento mas largas para problemas complejos.
- Procesamiento multilingue: con doce idiomas soportados, incluido el espanol, es adecuado para traduccion, resumen y generacion en entornos multilingues.
- Fine-tuning y postentrenamiento: al ser modelos base, sirven como punto de partida para ajuste fino con RWKV-PEFT en dominios especializados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a UncheatableEval para consultar el rendimiento en modelado de lenguaje y a un script de evaluacion de GPQA Diamond en el repositorio Albatross, pero no incluye cifras concretas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; al ser una RNN pura, el uso de memoria es constante independientemente de la longitud de la secuencia.
- GPU recomendadas: la model card reporta mediciones sobre RTX 5090 con el modelo de 7.2B en fp16.
- Cabe en GPU de consumo: si, segun las mediciones con RTX 5090; las variantes de 0.1B a 2.9B son aptas para GPU de consumo y moviles.
- Opciones de despliegue: libreria rwkv (pip), Albatross, rwkv-mobile, GGUF con Ollama, y scripts de conversion pth a GGUF.
- Latencia y throughput: mas de 145 tokens/s en decodificacion bsz1, mas de 10.250 tokens/s en bsz960 y 11.289 tokens/s en prefill bsz1 para el modelo de 7.2B fp16 sobre RTX 5090.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias
- La model card advierte de que no debe haber espacios al final de la entrada; hay que recortar el prompt para evitar respuestas en otro idioma.
- Al ser modelos base, no estan optimizados por defecto para chat sin aplicar las plantillas y parametros de decodificacion recomendados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Longitud de contexto no especificada, lo que limita la planificacion de despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento.
- El repositorio ocupa 821 GB, lo que exige planificar el almacenamiento y descargar solo las variantes necesarias.

## Enlaces
- Hugging Face: https://huggingface.co/BlinkDL/rwkv7-g1
- Demo y web oficial: https://rwkv.com/
- Repositorio de entrenamiento: https://github.com/BlinkDL/RWKV-LM
- Fine-tuning: https://github.com/Joluck/RWKV-PEFT
- Inferencia eficiente (Albatross): https://github.com/BlinkDL/Albatross
- Script de cuantizacion a GGUF: https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v7/quantize_rwkv7.py
- Script antiguo de conversion a GGUF: https://github.com/MollySophia/rwkv-mobile/blob/master/converter/convert_rwkv_pth_to_gguf.py
- Paquete pip: https://pypi.org/project/rwkv/
- Inferencia movil: https://github.com/MollySophia/rwkv-mobile
- RWKV Chat: https://rwkv.halowang.cloud/ y https://github.com/RWKV-APP/RWKV_APP
- Safetensors: https://huggingface.co/RWKV
- GGUF: https://huggingface.co/collections/shoumenchougou/rwkv7-gxx-gguf
- Mas GGUF y modelos moviles: https://huggingface.co/HaloWang/rwkv-weights y https://huggingface.co/mollysama/rwkv-mobile-models
- Ollama: https://ollama.com/shoumenchougou y https://ollama.com/mollysama
- Guia de prompts (function call y agente): https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v7/RWKV7-G1x-templates.txt
- Buenas practicas agenticas: https://agent.objects.rwkvos.com/en
- Evaluacion GPQA Diamond: https://github.com/BlinkDL/Albatross/blob/main/faster3a_2605/eval_gpqa_diamond.py
- UncheatableEval: https://huggingface.co/spaces/Jellyfish042/UncheatableEval
- GUI recomendada: https://github.com/BlinkDL/Albatross/blob/main/faster3a_2607/app4b.py
