# lightbyte/Gemma-4-E4B-Luchador-litert-lm

## Resumen

Gemma-4-E4B-Luchador-litert-lm es una conversión no oficial del modelo Gemma-4-E4B-Luchador de rpDungeon, un merge orientado a roleplay y escritura creativa construido sobre Gemma 4 E4B de Google. La conversión la firma el usuario lightbyte y su propósito es empaquetar el modelo en formato LiteRT-LM cuantizado a 4 bits para que pueda ejecutarse en dispositivos móviles (teléfonos Android), no en servidores. Es, por tanto, una pieza de despliegue en el borde (on-device) más que un modelo nuevo.

El modelo base es un merge de Gemma 4 E4B, la variante de eficiencia de la familia Gemma 4, y hereda su licencia Gemma Terms of Use. La conversión mantiene únicamente capacidad de texto, con una ventana de contexto declarada de 4.096 tokens, y se distribuye como un único fichero `.litertlm` de 4,63 GB. La model card advierte explícitamente de que no está revisada ni respaldada por rpDungeon ni por Google.

Su relevancia actual es acotada pero concreta: demuestra el flujo de conversión de un modelo de roleplay a LiteRT-LM con cuantización mixta (4 bits en bloques de 32, proyecciones por capa a 8 bits) y publica mediciones de rendimiento reales en un Pixel 11, lo que sirve como referencia para quien quiera llevar modelos de este tamaño a móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E4B; detalles no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | 4 bits en bloques de 32; proyecciones por capa a 8 bits (receta `gemma4_mixed48_b32_octav`) |
| Idiomas soportados | en (inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamaño del fichero | 4,63 GB |
| Modalidad | Solo texto |
| Librería | litert-lm (requiere LiteRT-LM 0.20 o superior) |
| Modelo base | rpDungeon/Gemma-4-E4B-Luchador (relación: quantized) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 E4B. Se trata de un merge de pesos (no de un entrenamiento desde cero) realizado por rpDungeon sobre Gemma 4 E4B, orientado a roleplay y escritura creativa, según los tags del repositorio. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha concreta está en el proceso de conversión: se empleó litert-torch 0.11.1 con la receta `gemma4_mixed48_b32_octav`, que aplica cuantización de 4 bits en bloques de 32 elementos y eleva a 8 bits las proyecciones por capa. El resultado es un artefacto optimizado para inferencia en el dispositivo mediante LiteRT-LM, con backend GPU o CPU. La model card indica que el modelo soporta un modo de razonamiento configurable (etiquetas think) que en el ejemplo de uso se desactiva.

## Capacidades

- Generación de texto para roleplay y escritura creativa, objetivo principal del merge.
- Conversaciones multi-turno con mensaje de sistema para tarjetas de personaje (character cards).
- Modo de razonamiento configurable mediante etiquetas think (desactivado por defecto en el ejemplo de la model card).
- Muestreo configurable: top_k, top_p y temperature expuestos en la API de LiteRT-LM.
- Ejecución en dispositivo (on-device) en teléfonos Android mediante LiteRT-LM.
- Solo texto: no hay soporte de visión, audio ni otras modalidades.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del modo think.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Roleplay y ficción interactiva en móvil: el modelo está afinado para interpretar personajes y mantener escenas narrativas; con 4.096 tokens de contexto puede sostener diálogos multi-turno con una tarjeta de personaje en el mensaje de sistema, y su formato LiteRT-LM permite distribuirlo como app Android sin conexión.
- Asistentes de escritura creativa offline: un editor móvil podría integrar el modelo para sugerir diálogos o continuar escenas sin enviar texto a un servidor, lo que resulta adecuado por su tamaño de 4,63 GB y su ejecución local.
- Prototipado de experiencias conversacionales en el borde: equipos que quieran validar una idea de chatbot con personalidad en un Pixel 11 pueden usar este artefacto como referencia de rendimiento (8,9 tokens/s en GPU) antes de invertir en un despliegue mayor.
- Demostración de conversión de modelos a LiteRT-LM: sirve como ejemplo práctico de la receta `gemma4_mixed48_b32_octav` y de la API de LiteRT-LM 0.20 para quien necesite replicar el pipeline con otros merges.
- Aplicaciones de entretenimiento sin conectividad: juegos narrativos o novelas visuales en Android que requieran generación de texto local y no puedan depender de red, aceptando el coste de latencia medido (4,5 s para leer un chat de 1.300 tokens en GPU).
- Evaluación comparativa de backends en móvil: el par de mediciones CPU (4 hilos) frente a GPU del mismo dispositivo permite calibrar expectativas de rendimiento en hardware similar antes de elegir backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de latencia y throughput en un Pixel 11 con LiteRT-LM 0.20.1 y un chat de 1.300 tokens:

| Métrica | GPU | CPU (4 hilos) |
|---|---|---|
| Carga inicial | 23 s (primera vez) | 12 s |
| Lectura del chat | 4,5 s | 16 s |
| Escritura | 8,9 tokens/s | 3 a 6 tokens/s |

El autor advierte de que son una sola ejecución por backend y que la calidad de escritura se juzgó leyendo dos escenas cortas de roleplay, no con un benchmark formal.

## Requisitos de hardware

- Almacenamiento: 4,63 GB para el fichero `.litertlm`; se recomienda margen adicional para la app y la caché.
- VRAM/RAM: no se especifica un requisito mínimo; el artefacto está pensado para teléfonos Android y se ejecuta con backend GPU o CPU. El tamaño de pesos en 4 bits sugiere que debe caber en la memoria unificada de un dispositivo de gama alta, pero no hay cifra publicada.
- GPU recomendadas: no se indican modelos de GPU de escritorio; el único hardware medido es un Pixel 11 (GPU integrada y CPU de 4 hilos).
- ¿Cabe en GPU de consumo? No hay datos para GPU de escritorio; el formato LiteRT-LM está orientado a móvil, no a RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM 0.20 o superior (única librería soportada según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la sección anterior (8,9 tokens/s en GPU, 3 a 6 tokens/s en CPU de 4 hilos, en Pixel 11).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Luchador-litert-lm (esta ficha) | no disponible | 4.096 | `.litertlm` 4 bits | Gemma Terms of Use | Hugging Face, 0 descargas |
| rpDungeon/Gemma-4-E4B-Luchador | no disponible | no disponible | safetensors (presumiblemente) | Gemma Terms of Use | Hugging Face (modelo base) |
| Gemma 4 E4B (Google) | no disponible | no disponible | no disponible | Gemma Terms of Use | no disponible en la información |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, revisada ni respaldada por rpDungeon ni por Google; el autor lo declara explícitamente.
- Solo inglés: el campo `language` del repositorio indica únicamente `en`.
- Contexto corto: 4.096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Solo texto: sin visión, audio ni otras modalidades.
- Sin datos sobre tool calling, function calling ni uso agéntico; no debe asumirse su disponibilidad.
- Riesgo de alucinación: no evaluado en la información disponible; es un modelo de roleplay, no un asistente factual.
- Comportamiento ante peticiones maduras o dañinas no probado, según reconoce la model card.
- Rendimiento medido en una sola ejecución y un solo dispositivo (Pixel 11); los números pueden no generalizarse a otro hardware.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos; deben consultarse `NOTICE.txt` y `GEMMA_TERMS.txt` incluidos en el repositorio.
- Dependencia de LiteRT-LM 0.20 o superior; no hay soporte documentado para otros runtimes.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lightbyte/Gemma-4-E4B-Luchador-litert-lm
- Modelo base: https://huggingface.co/rpDungeon/Gemma-4-E4B-Luchador
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- LiteRT-LM (librería de despliegue): no disponible en la información proporcionada
- litert-torch 0.11.1 (herramienta de conversión): no disponible en la información proporcionada
