# abbuibuibui/TioKlarus-Lora

## Resumen

TioKlarus-Lora es un LoRA de personaje no oficial para Tio Klarus, personaje de la serie *Arifureta: From Commonplace to World's Strongest*, entrenado sobre el modelo base AutismMix Pony (derivado de SDXL). Lo publica el usuario abbuibuibui en Hugging Face como un repositorio de la librería diffusers con 3,2 GB de tamaño total.

El repositorio contiene únicamente la línea de pesos AutismMix Pony, ubicados en la carpeta `autism_pony/`. El autor advierte explícitamente de que estos archivos no deben cargarse sobre Illustrious ni MOSS, ya que son modelos base distintos. El archivo recomendado es `autism_pony/tio_klarus-000006.safetensors` (época E6, 456.519.332 bytes, SHA-256 `9c84c4efa6786c38930a448b70217efe60e8df415dfe0cf47f3361ed30fc0b36`), que debe usarse con un peso de 1.0.

Se trata de un LoRA de nicho orientado a la generación de imágenes de un personaje concreto, con rasgos verificados (pelo largo negro, ojos dorados, cuernos de dragón, orejas puntiagudas y kimono negro con ribetes rojos). No es un modelo de lenguaje: no genera texto ni código, sino que modifica el comportamiento de un modelo de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (modelo base AutismMix Pony) |
| Parametros totales | no disponible (rank 64 / alpha 32 durante el entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (etiquetas de prompt y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo es un LoRA (Low-Rank Adaptation) de rango 64 con alpha 32, aplicado sobre el modelo base AutismMix Pony, que a su vez es un derivado de SDXL orientado a la generacion de imagenes en estilo anime. El entrenamiento se realizo con 64 imagenes fijas (stills), con 2 repeticiones por imagen, 7 epocas y aproximadamente 224 pasos de optimizador. Las leyendas (captions) se redactaron en prosa en lenguaje natural, sin token disparador separado para la ropa: la vestimenta se describe directamente en el prompt.

El autor documenta el uso de la receta de prompt con tokens de calidad propios de Pony (`score_9, score_8_up, score_7_up, source_anime`) junto con el token disparador `tio_klarus` y una lista de rasgos fisicos. Las imagenes de muestra se generaron con AutismMix Confetti a 832x1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se han publicado detalles sobre el dataset de entrenamiento mas alla del numero de imagenes y epocas, ni sobre tecnicas de regularizacion o aumentos de datos.

## Capacidades

- Generacion de imagenes de un personaje concreto (Tio Klarus) mediante prompt de texto sobre modelos base Pony/SDXL.
- Control de atributos fisicos verificados: pelo largo negro, ojos dorados, cuernos de dragon, orejas puntiagudas y kimono negro con ribetes rojos.
- Soporte de descripcion de vestimenta en lenguaje natural dentro del prompt (no hay token de ropa independiente).
- Prompts negativos documentados para evitar confusion con otros personajes (por ejemplo, pelo corto blanco, parche negro, ojos marrones, sombrero blanco de sacerdote).
- Compatibilidad con la libreria diffusers.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo de difusion de imagenes.

## Casos de uso

- Ilustracion de fan art: generar imagenes del personaje en poses y escenarios variados (retrato, saludo, plano medio) usando el token `tio_klarus` y los rasgos canonicos en el prompt.
- Creacion de hojas de personaje: producir variaciones controladas de expresion y vestuario para referencia visual, aprovechando que la ropa se describe en prosa y no depende de un token fijo.
- Generacion de material para proyectos derivados de Arifureta: ilustraciones para fan fiction, wikis o contenido de comunidad, siempre respetando la licencia y los derechos del personaje.
- Prototipado visual de escenas: combinar el LoRA con prompts de entorno (interior, cueva, etc.) para explorar composiciones antes de encargar arte final.
- Integracion en pipelines de diffusers: cargar el safetensors en un flujo de generacion por lotes para producir conjuntos de imagenes con parametros fijos (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Experimentacion con LoRA de personaje: servir como ejemplo de entrenamiento de bajo rango (rank 64 / alpha 32, 64 imagenes, 7 epocas) para quienes estudian el ajuste fino de SDXL en estilos anime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo incluye cuatro imagenes de muestra seleccionadas de la epoca E6, que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, los requisitos son los del modelo base AutismMix Pony (no documentados en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria diffusers (indicada en las etiquetas del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, este LoRA comparte categoria con otros LoRA de personaje para SDXL/Pony, pero no se dispone de datos de parametros, contexto ni rendimiento de alternativas concretas.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos solo son validos para la linea AutismMix Pony; el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.
- El archivo sin numerar `autism_pony/tio_klarus.safetensors` corresponde a la epoca E7 y no es el recomendado; el archivo recomendado es `tio_klarus-000006.safetensors` (E6) con peso 1.0.
- Las captions estan en prosa en lenguaje natural, por lo que el modelo puede requerir prompts descriptivos y detallados para mantener los rasgos canonicos.
- Riesgo de confusion con otros personajes si no se usan los prompts negativos documentados.
- Licencia creativeml-openrail-m: conviene revisar sus condiciones antes de cualquier uso comercial.
- No hay evaluacion completa publicada (solo cuatro imagenes de muestra), por lo que el rendimiento en poses o escenarios no documentados es incierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/TioKlarus-Lora
- README en chino (referenciado en la model card): ./README_zh.md (ruta relativa dentro del repositorio)
- Carpeta de pesos AutismMix Pony: `autism_pony/` dentro del repositorio
