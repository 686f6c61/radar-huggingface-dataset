# abbuibuibui/TortureTortura-Lora

## Resumen

Torture Tortura es un LoRA de personaje no oficial para el personaje homónimo de la serie *Tis Time for "Torture," Princess*, entrenado sobre la línea AutismMix Pony de SDXL. Lo publica el usuario abbuibuibui en Hugging Face bajo la librería diffusers y la licencia CreativeML OpenRAIL-M. El repositorio contiene únicamente los pesos de la línea AutismMix Pony, en la carpeta `autism_pony/`; el autor indica que los ficheros para WAI/Illustrious y MOSS-Image se añadirán más adelante.

El LoRA está pensado para generar imágenes del personaje con el aspecto verificado de pelo negro corto, ojos rojos y cuernos demoníacos, usando el token disparador `torture_tortura` junto con la receta de prompting de Pony (etiquetas `score_9`, `score_8_up`, etc.). El fichero recomendado es `autism_pony/torture_tortura-000006.safetensors` (época 6), con un tamaño de 456.512.412 bytes y SHA-256 `5364fb15bc4fdfd224769fd935e696491bf6eaca049028393739b4694b78efe9`.

Es relevante para quien necesite un adaptador ligero y reutilizable para generar fan art de este personaje dentro de flujos SDXL basados en Pony, aunque no es un modelo base ni un modelo de lenguaje: es un adaptador de difusión de un solo personaje con un conjunto de entrenamiento pequeño (56 imágenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (línea AutismMix Pony) |
| Parametros totales | no disponible (rank 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 64 y alpha 32 aplicado sobre un modelo base SDXL de la familia AutismMix Pony. El entrenamiento usó 56 imágenes fijas (stills), con 3 repeticiones por imagen, 7 épocas y aproximadamente 294 pasos de optimizador. Las leyendas (captions) están en prosa en lenguaje natural; no existe un token separado para la ropa, por lo que la vestimenta debe describirse en el prompt. Los prompts con ojos cerrados omiten el color de ojos.

El repositorio publica los checkpoints de época `torture_tortura-000001` a `torture_tortura-000006` (E1–E6) y un fichero sin numerar `torture_tortura.safetensors` que corresponde a E7 y no es el recomendado. El autor recomienda E6 con peso 1.0. Las imágenes de muestra se generaron en AutismMix Confetti con 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generación de imágenes de un personaje concreto (Torture Tortura) sobre modelos SDXL de la línea Pony.
- Control del aspecto verificado del personaje: pelo negro corto, ojos rojos y cuernos demoníacos, mediante el token `torture_tortura`.
- Compatibilidad con la receta de prompting de Pony: etiquetas de calidad `score_9, score_8_up, score_7_up` y `source_anime`.
- Descripción de vestimenta y escena mediante lenguaje natural en el prompt (sin token de outfit dedicado).
- Prompt negativo específico para evitar rasgos de otros personajes (pelo rubio largo, ojos azules, corona pequeña, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá de las etiquetas en inglés y chino de la model card.
- No incluye modo de pensamiento, visión ni audio.

## Casos de uso

- Generación de fan art del personaje: usar el LoRA con peso 1.0 sobre AutismMix Pony o Confetti y el prompt de la receta para obtener retratos consistentes del personaje en distintas poses y vestimentas.
- Creación de ilustraciones para ficción o cómics de fans: el adaptador mantiene rasgos canónicos (pelo, ojos, cuernos) mientras se varía la ropa y el escenario mediante descripciones en prosa.
- Producción de hojas de personaje: generar múltiples variantes con distintos atuendos (camisa blanca, chaqueta azul) para construir una referencia visual coherente.
- Integración en pipelines de generación por lotes con diffusers: el LoRA se carga como adaptador sobre el modelo base y permite renderizar series de imágenes con seeds y prompts controlados.
- Prototipado de escenas para proyectos de animación o storyboard: generar keyframes rápidos del personaje en planos medios con iluminación interior.
- Experimentación con adaptadores de personaje en SDXL/Pony: sirve como ejemplo de LoRA de rango 64 entrenado con un dataset pequeño (56 imágenes) y captions en prosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta dos imágenes de muestra de E6 a peso 1.0 y no presenta una matriz de evaluación completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, los requisitos vienen determinados por el modelo base (típicamente 8–12 GB en consumer GPU para SDXL a 832×1216 con optimizaciones).
- GPU recomendadas: no disponible en la información proporcionada; cualquier GPU capaz de ejecutar SDXL (por ejemplo, RTX 3060 12 GB en adelante) debería poder cargar el adaptador.
- Cabe en consumer GPU: previsiblemente sí, siempre que el modelo base SDXL quepa; el LoRA en sí ocupa unos 456 MB.
- Opciones de despliegue: diffusers (librería declarada), así como herramientas compatibles con LoRA de SDXL (por ejemplo, Automatic1111/Forge, ComfyUI) aunque no se mencionan explícitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos publicados corresponden solo a la línea AutismMix Pony; el autor advierte explícitamente de que no deben cargarse en Illustrious ni en MOSS.
- El fichero sin numerar `torture_tortura.safetensors` es E7 y no es el recomendado; usar E6 a peso 1.0.
- Dataset de entrenamiento muy pequeño (56 imágenes), lo que puede limitar la generalización a poses, ángulos y expresiones no vistas.
- No hay token separado para la ropa: si no se describe la vestimenta en el prompt, el resultado puede ser inconsistente.
- Los prompts con ojos cerrados deben omitir el color de ojos para evitar artefactos.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (no generar contenido ilegal o dañino según los términos de OpenRAIL); conviene revisar las cláusulas antes de producción.
- Riesgo de sesgos y de alucinación visual propio de los modelos de difusión SDXL/Pony; no hay evaluación publicada de sesgos.
- Idiomas soportados limitados a etiquetas en inglés y chino; los prompts en otros idiomas no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/TortureTortura-Lora
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
