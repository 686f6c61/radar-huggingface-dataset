# abbuibuibui/ChizuruMizuhara-Lora

## Resumen

Chizuru Mizuhara (Rent-a-Girlfriend) es un LoRA de personaje no oficial para Stable Diffusion XL (SDXL), entrenado sobre la línea AutismMix Pony, que reproduce el personaje de Chizuru Mizuhara de la obra *Rent-a-Girlfriend*. Lo publica el usuario `abbuibuibui` en Hugging Face como derivado hecho por aficionados, sin vinculación con los titulares de derechos del personaje ni de la obra original.

El repositorio ocupa 3,2 GB e incluye pesos en formato safetensors bajo el directorio `autism_pony/`, además de imágenes de muestra. El archivo recomendado es `autism_pony/chizuru-000006.safetensors` (epoch E6, 456.504.076 bytes), pensado para usarse con fuerza 1.0 sobre AutismMix Pony; las imágenes de muestra se generaron con AutismMix Confetti. En el momento de la consulta el repositorio registra 0 descargas y 0 me gusta.

Su relevancia es acotada: se trata de un LoRA de personaje de nicho, con una receta de generación concreta (prompt de activación, negativos y parámetros de muestreo documentados) y una licencia CreativeML OpenRAIL-M que impone restricciones de uso. El autor advierte que los pesos actuales solo son compatibles con la línea AutismMix Pony y no deben cargarse en Illustrious ni en MOSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, línea AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA; rango 64, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión de imágenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (compatible con la librería diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 entrenado sobre un modelo base de la familia SDXL, en concreto AutismMix Pony. El repositorio declara únicamente la línea AutismMix Pony por el momento; el autor indica que los archivos para WAI/Illustrious se añadirán más adelante en la raíz y los de MOSS-Image en el directorio `moss/`. Las leyendas de entrenamiento son prosa en lenguaje natural y describen la identidad del personaje como "long brown hair, brown eyes"; la ropa se describe en el prompt y no existe un token específico de vestuario.

El entrenamiento empleó 57 imágenes fijas, con 3 repeticiones, 7 épocas y 378 pasos de optimizador. Los archivos `chizuru-000001` a `chizuru-000006` corresponden a las épocas E1 a E6, mientras que el archivo sin numerar `autism_pony/chizuru.safetensors` corresponde a E7 y no es el recomendado. La receta de generación documentada es: prompt positivo con `score_9, score_8_up, score_7_up, source_anime, 1girl, solo, chizuru, long brown hair, brown eyes, medium shot, white shirt, looking at viewer, indoor`; negativos con `source_pony, source_furry, monochrome, greyscale, extra person, 1boy, male, multiple girls, 2girls, short blonde hair, pink tips, short black hair, blue hair ribbon, pink hair, long black hair, blue streaks, pink eyes`; y muestreo a 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2. En prompts con ojos cerrados se omite el color de ojos.

## Capacidades

- Generación de imágenes del personaje Chizuru Mizuhara sobre modelos SDXL de la línea AutismMix Pony.
- Reproducción de atributos de identidad fijados en las leyendas: pelo largo castaño y ojos marrones.
- Variación de vestuario mediante descripción en lenguaje natural en el prompt (camisa blanca, chaqueta roja, uniforme escolar, entre otros), sin token de vestuario dedicado.
- Composición de escenas con múltiples elementos descritos en el prompt (plano medio, mirada al espectador, interior).
- Etiquetas de calidad y linaje propias de Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`) y negativos específicos para evitar rasgos de otros personajes.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales de entrada.

## Casos de uso

- Ilustración de fan art: generar retratos y escenas del personaje con la receta documentada (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para uso personal o en comunidades de aficionados, siempre respetando la licencia y los derechos del personaje.
- Creación de fichas de personaje consistentes: usar el LoRA con fuerza 1.0 sobre AutismMix Pony para mantener rasgos estables (pelo largo castaño, ojos marrones) entre distintas poses y vestuarios.
- Variaciones de vestuario: describir en el prompt prendas como camisa blanca, chaqueta roja o uniforme escolar para producir conjuntos coherentes del personaje sin necesidad de tokens adicionales.
- Integración en pipelines de diffusers: cargar el adaptador safetensors en un flujo de generación por lotes para producir series de imágenes con semilla y parámetros fijos.
- Pruebas de compatibilidad de modelos base: comparar la salida de E6 frente a E7 y frente a AutismMix Confetti para evaluar qué checkpoint conserva mejor la identidad.
- Experimentación en investigación de adaptadores: servir como caso de estudio de LoRA de personaje con rango 64/alpha 32 y 378 pasos de optimizador sobre un dataset pequeño (57 imágenes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta cinco imágenes de muestra seleccionadas de E6, sin matriz de evaluación completa.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al tratarse de un LoRA sobre SDXL, los requisitos vienen determinados por el modelo base cargado.
- GPU recomendadas: no disponible de forma específica; el autor no indica GPU empleadas en el entrenamiento ni en la inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es diffusers; no se mencionan otros backends.
- Latencia y throughput: no disponibles; la única referencia operativa es el muestreo a 24 pasos con Euler a, CFG 6 y CLIP skip 2 a 832×1216.
- Tamaño del archivo recomendado: `autism_pony/chizuru-000006.safetensors`, 456.504.076 bytes, con SHA-256 `723de4be8217e0e4f99bad687e3e79abbca2ffce7b867988984c24cb56ea6496`. El repositorio completo ocupa 3,2 GB.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de otros LoRA de personaje comparables ni métricas para establecer una comparación cuantitativa.

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChizuruMizuhara-Lora | LoRA sobre SDXL (línea AutismMix Pony) | No aplica | No disponible | CreativeML OpenRAIL-M | Hugging Face, 0 descargas y 0 me gusta |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos actuales solo funcionan con la línea AutismMix Pony. El autor advierte explícitamente de que no se carguen en Illustrious ni en MOSS.
- Sesgo de linaje: las etiquetas de calidad Pony (`score_9`, `score_8_up`, `score_7_up`) y el negativo recomendado están ajustados a ese linaje; usarlos con otro modelo base puede degradar el resultado.
- Riesgo de reproducción imperfecta del personaje: el entrenamiento se hizo con 57 imágenes fijas, 7 épocas y 378 pasos de optimizador; no se documenta una evaluación sistemática por épocas ni una matriz comparativa.
- Riesgo de deriva de identidad y alucinación visual: sin los atributos de identidad y los negativos en el prompt, el modelo puede introducir rasgos de otros personajes (por ejemplo, pelo corto rubio, puntas rosas o lazo azul), tal como refleja la lista de negativos.
- Restricciones de licencia: CreativeML OpenRAIL-M impone condiciones de uso y restricciones de aplicación; el repositorio es un derivado hecho por aficionados y no un producto oficial, y los derechos del personaje y de la obra original siguen en manos de sus titulares.
- Uso comercial: no disponible una autorización explícita adicional por parte del autor más allá del texto de la licencia CreativeML OpenRAIL-M.
- Datos de rendimiento ausentes: no hay benchmarks, latencias ni requisitos de VRAM documentados.
- Repositorio incompleto: el autor anuncia versiones para WAI/Illustrious y MOSS-Image que todavía no están publicadas.
- Idiomas: la ficha declara en y zh, pero el uso principal es mediante prompts en inglés con las etiquetas del linaje Pony.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/ChizuruMizuhara-Lora
- Model card en ingles: https://huggingface.co/abbuibuibui/ChizuruMizuhara-Lora (README.md)
- Model card en chino: ./README_zh.md (enlace relativo dentro del repositorio)
- Pesos recomendados: `autism_pony/chizuru-000006.safetensors` dentro del repositorio
- Directorios de muestra: `./showcase_autism_pony/` dentro del repositorio
