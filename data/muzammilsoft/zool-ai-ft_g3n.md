# muzammilsoft/Zool-AI-FT_g3n

## Resumen
Zool-AI-FT_g3n v3 es un ajuste fino experimental del modelo multimodal Gemma 3n E4B-it de Google, desarrollado por el usuario muzammilsoft para el proyecto Zool-AI. Su objetivo es ofrecer un asistente conversacional que entienda y responda en dialecto sudanés del árabe dentro de la aplicación móvil Zool-AI.

El ajuste se realizó mediante QLoRA con Unsloth sobre un conjunto de datos sintético propio: 240 ejemplos de instrucción, 60 de replay general y 12 de replay de imagen. Solo se entrenaron las capas de lenguaje, manteniendo congelados los torres de visión y audio del modelo base.

Es relevante ahora como ejemplo de adaptación de un modelo base grande a un dialecto concreto con recursos muy limitados, pero el propio autor lo califica como experimental y no listo para producción: la conversión al formato móvil LiteRT-LM no está completada y el GGUF no se puede instalar directamente en la aplicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3n), adaptador LoRA sobre modelo base |
| Parámetros totales | No disponible (modelo base Gemma 3n E4B-it) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 8192 tokens (configuración sugerida en llama.cpp) |
| Tipos de cuantización | Q4_K_M (GGUF); safetensors en precisión nativa |
| Idiomas soportados | Árabe (dialecto sudanés) e inglés |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors, GGUF, LoRA (adaptadores) |

## Arquitectura y entrenamiento
El modelo parte de Gemma 3n E4B-it, una arquitectura multimodal de Google que combina procesamiento de texto, imagen y audio. El ajuste fino se aplicó únicamente sobre las capas de lenguaje mediante QLoRA con la librería Unsloth, con rango LoRA r=8, tasa de aprendizaje 5e-5, dos épocas, entrenamiento completion-only y dropout 0.05. La función de pérdida de evaluación descendió de 2.096 a 1.837.

Los datos de entrenamiento son sintéticos y originales: 240 ejemplos de instrucción (SFT), 60 ejemplos de replay general y 12 de replay de imagen para mitigar el olvido catastrófico. Se mantuvo un conjunto de evaluación reservado de 40 ejemplos. El autor indica que la versión 1 se descartó por degradación de respuestas y la versión 2 resultó demasiado conservadora; la v3 es la que mejores resultados experimentales obtuvo, aunque con mejoras parciales en estilo y algunos significados.

## Capacidades
- Generación de texto conversacional en árabe estándar y dialecto sudanés.
- Comprensión y respuesta en inglés.
- Mantiene capacidades generales de razonamiento, código y matemáticas del modelo base (según la comparación antes/después del autor).
- Capacidad multimodal heredada del modelo base (visión y audio), aunque no operativa en todas las configuraciones de despliegue: los torres de visión y audio quedaron congelados durante el ajuste.
- Soporte de conversación multi-turno con ventana de hasta 8192 tokens en configuración sugerida.
- Identidad configurable mediante system prompt (el autor recomienda instrucciones explícitas para que el modelo no se atribuya a Google).

## Casos de uso
- Asistente conversacional en dialecto sudanés dentro de la aplicación Zool-AI: el modelo responde en variantes del sudanés (este, norte, oeste, juvenil) con un system prompt adecuado, aprovechando la ventana de contexto para conversaciones multi-turno.
- Atención al cliente regional en árabe sudanés: puede gestionar consultas sobre comercio, electricidad, reuniones familiares y corrección de frases, según la comparación antes/después documentada por el autor.
- Pruebas de investigación sobre ajuste de dialectos de bajos recursos: el repositorio documenta la receta completa (LoRA, hiperparámetros, evaluación reservada) y sirve como referencia reproducible con solo 240 ejemplos.
- Generación de código y resolución de problemas matemáticos: el modelo conserva estas capacidades del base, aunque el autor advierte que el foco del ajuste es el dialecto.
- Prototipado de asistentes con identidad personalizada: mediante system prompt se puede definir personalidad, tono y restricciones del asistente.
- Evaluación de limitaciones de modelos pequeños en dialectos: el autor documenta que términos específicos como «hsi» o «nabri» no se aprenden solo con las pesas y requieren RAG con un diccionario de 267 términos.
- Despliegue en servidor o escritorio mediante llama.cpp con API compatible con OpenAI para pruebas de integración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta una comparación cualitativa antes/después sobre 20 preguntas: el árabe general, el código y la aritmética se conservaron; las respuestas v3 son más cortas y más cercanas al sudanés en temas de mercado, electricidad, reuniones y corrección de frases; no mejoraron vocabulario específico como «hsi», «nabri», «kidi aqif» o «nakasir al-baye'». También menciona pérdida de evaluación de 2.096 a 1.837 durante el entrenamiento.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; al ser un modelo base de la familia Gemma 3n E4B-it cuantizado Q4_K_M, el autor sugiere ejecutarlo con llama.cpp en servidor o escritorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el autor indica que el GGUF está pensado para llama.cpp en servidor, computadora o InstaBox.
- Opciones de despliegue: llama-server con el archivo `Zool-AI-FT_g3n-Q4_K_M.gguf` (por ejemplo, puerto 8080, contexto 8192) y API OpenAI-compatible; también el directorio `merged/` con transformers.
- El formato LiteRT-LM (`.litertlm`) para móvil está pendiente; el autor reporta dos fallos por OOM en Kaggle al intentar la conversión.
- Latencia y throughput: no disponibles; el autor advierte que el contexto largo cerca del límite es lento en móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zool-AI-FT_g3n v3 | No disponible (base Gemma 3n E4B-it) | Hasta 8192 tokens configurados | Árabe sudanés, inglés | Gemma Terms of Use | Experimental; sin formato móvil |
| Gemma 3n E4B-it | No disponible | No disponible | Multilingüe | Gemma Terms of Use | Oficial de Google |
| Adaptaciones dialectales similares | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable en la información es el propio modelo base Gemma 3n E4B-it, del que hereda arquitectura y capacidades generales.

## Limitaciones y advertencias
- Es una versión experimental (v3), no una publicación final; el propio autor lo indica así.
- Conjunto de entrenamiento muy reducido (240 ejemplos SFT), lo que limita la cobertura de dialectos del este, norte, oeste y juventud; se necesita revisión por hablantes nativos.
- La identidad del asistente no está fijada en los pesos: sin system prompt, puede atribuirse a Google.
- Vocabulario específico sudanés insuficiente; el autor recomienda RAG con un diccionario de 267 términos en lugar de aumentar la tasa de aprendizaje.
- El audio no está soportado en llama.cpp para este modelo y el `mmproj` de audio está incompleto; la imagen depende del modelo base oficial o de la nube.
- El contexto largo cerca del límite es lento en móvil; se recomiendan respuestas cortas.
- Licencia: Gemma Terms of Use (no Apache). El uso y la distribución comercial están permitidos con obligaciones de propagar restricciones de uso (sección 3.2 y política de uso prohibido), entregar copia de la licencia a cada receptor (`GEMMA_TERMS_OF_USE.txt`), incluir avisos de modificación destacados y el archivo `Notice`. No se permite implicar respaldo de Google.
- Riesgo de alucinación inherente a un ajuste tan pequeño; el autor pide al modelo reconocer cuando no conoce un término.
- El formato para la aplicación móvil (`.litertlm`) no está terminado, por lo que no hay instalación directa en Zool-AI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muzammilsoft/Zool-AI-FT_g3n
- Modelo base: https://huggingface.co/google/gemma-3n-E4B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
