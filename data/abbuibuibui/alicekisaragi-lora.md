# abbuibuibui/AliceKisaragi-Lora

## Resumen

AliceKisaragi-Lora es un LoRA de personaje no oficial para el personaje Alice Kisaragi de la obra *Combatants Will Be Dispatched!*, entrenado sobre el modelo base AutismMix Pony (una variante de SDXL orientada a estilos anime/Pony). Lo publica el usuario abbuibuibui en Hugging Face bajo la librería diffusers y la licencia CreativeML OpenRAIL-M. El repositorio almacena exclusivamente los pesos de la línea AutismMix Pony (carpeta `autism_pony/`), y el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.

El modelo resuelve un problema muy concreto: fijar la identidad visual de un personaje concreto (pelo largo rubio, pinza blanca, ojos azules) en un pipeline de generación de imagen SDXL mediante un adaptador de bajo rango. Con 56 imágenes de entrenamiento, 7 épocas y rango 64/alpha 32, es un LoRA ligero (el archivo recomendado E6 ocupa unos 456 MB) pensado para inferencia con ComfyUI, Automatic1111 o diffusers.

Su relevancia es acotada dentro del ecosistema open source: se trata de un derivado fan-made de un personaje con derechos de terceros, con cero descargas y cero likes en el momento de la ficha, y cuyo uso responsable depende de respetar la licencia OpenRAIL-M y los derechos de la obra original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linaje AutismMix Pony |
| Parametros totales | no disponible (rango 64 / alpha 32 según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors de LoRA; el repo ocupa 3,2 GB en total) |
| Idiomas soportados | en, zh (etiquetas de la model card; prompts en inglés recomendado) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (fichero E6 de 456.494.068 bytes) |

## Arquitectura y entrenamiento

Es un adaptador LoRA de rango 64 con alpha 32 entrenado sobre el modelo base AutismMix Pony (SDXL). Los ficheros se organizan en la carpeta `autism_pony/`: `alice_kisaragi-000001` a `alice_kisaragi-000006` corresponden a las épocas E1–E6, y el fichero sin numerar `autism_pony/alice_kisaragi.safetensors` es la época E7, que el autor marca explícitamente como no recomendada. El autor indica que en el futuro añadirá ficheros de WAI/Illustrious en la raíz y de MOSS-Image en `moss/`, pero en el momento de la ficha solo está disponible la línea AutismMix Pony.

El entrenamiento se realizó con 56 imágenes fijas, 3 repeticiones, 7 épocas, rango 64 / alpha 32 y 378 pasos del optimizador. Las leyendas (captions) son prosa en lenguaje natural; la identidad del personaje se activa con el token `alice_kisaragi` junto con la descripción `long blonde hair, white hairclip, blue eyes`. No hay token separado para la ropa: el vestuario se describe en el prompt. Las imágenes de muestra (dos seleccionadas) se generaron en AutismMix Confetti con 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generación de imágenes de un personaje concreto (Alice Kisaragi) en estilo anime/Pony mediante el token `alice_kisaragi` y la descripción de rasgos fijos.
- Condicionamiento por prompt de texto en inglés (el autor recomienda prompts en inglés; la tarjeta está también en chino).
- Compatibilidad con prompts de estilo Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Control de vestuario mediante descripción textual en el prompt, sin trigger adicional.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión de imagen, no un LLM.
- No dispone de modo "thinking", visión ni audio.
- Capacidad multilingüe limitada al par en/zh declarado en las etiquetas; el funcionamiento real se demuestra con prompts en inglés.

## Casos de uso

- Ilustración de fan art de Alice Kisaragi: usar el token `alice_kisaragi` con los rasgos fijos (pelo largo rubio, pinza blanca, ojos azules) para obtener bustos y planos medios consistentes con la receta documentada (832×1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Generación de variantes de vestuario para un mismo personaje: como el vestuario no tiene trigger separado, se puede pedir en el prompt (por ejemplo, "white dress", "upper dress") manteniendo la identidad mediante el token.
- Creación de material para proyectos de aficionados (fanzines, guiones gráficos, storyboards de fan fiction): un LoRA de 456 MB se integra en flujos de ComfyUI o Automatic1111 sin sobrecarga de hardware.
- Pruebas de consistencia de personaje en pipelines de generación de imagen: útil como caso de estudio de LoRA de rango 64/alpha 32 entrenado con solo 56 imágenes.
- Integración en demostraciones de diffusers personalizadas: el repo declara `library_name: diffusers` y `tags: diffusers, sdxl`, por lo que se puede cargar como adaptador en scripts Python.
- Evaluación comparativa de linajes de base (AutismMix Pony frente a Confetti): el autor documenta que las muestras se renderizaron en AutismMix Confetti aunque el LoRA se entrenó en AutismMix Pony, lo que sirve para comparar estilos de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, comparativas con otros LoRA de personaje), solo dos imágenes de muestra seleccionadas y el hash SHA-256 del fichero E6 (`87348bfaeee8ec061982fc159b993180bba1b4e5b95a7e5f7563a64c5631b84e`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint base SDXL (AutismMix Pony), no del LoRA, que solo añade ~456 MB de pesos.
- GPU recomendadas: no disponible en la información disponible; para SDXL se suelen usar RTX 3090/4090, A100 o H100, pero el autor no publica requisitos.
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: diffusers (declarado en la model card), y por compatibilidad con SDXL, pipelines que lo soporten; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no tienen sentido para difusión de imagen).
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio completo: 3,2 GB; fichero recomendado E6: 456.494.068 bytes.

## Comparativa con modelos similares

No se han proporcionado alternativas comparables en la información disponible. Como referencia estructural, este LoRA pertenece a la categoría de LoRA de personaje para SDXL/Pony, pero no se dispone de datos de correlación con otros LoRA de personaje ni de métricas para establecer una comparativa cuantitativa.

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliceKisaragi-Lora (este) | AutismMix Pony (SDXL) | LoRA rango 64 / alpha 32 | no aplica | creativeml-openrail-m | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un derivado fan-made no oficial: derechos del personaje y obra original en manos de sus titulares; el uso comercial debe evaluarse con cuidado.
- Licencia creativeml-openrail-m: impone restricciones de uso (uso responsable prohibido en ciertos casos) y obligaciones de atribución.
- Avu solitario de linaje: la model card advierte de que los pesos solo pertenecen a AutismMix Pony y no deben cargarse en Illustrious ni en MOSS; los ficheros para esas variantes aún no existen.
- E7 (el fichero sin numerar) no está recomendado: debe usarse E6 a fuerza 1.0 (`alice_kisaragi-000006.safetensors`).
- Riesgo de sobreajuste con 56 imágenes y 7 épocas; no hay evaluación exhaustiva, solo dos muestras seleccionadas.
- La consistencia de la identidad depende del prompt: hay que incluir el token y los rasgos (`long blonde hair, white hairclip, blue eyes`); sin ellos el personaje puede no aparecer.
- Posible riesgo de fuga de estilos no deseados por el uso de un prompt negativo extenso y específico documentado; hay que reproduzirlo para resultados comparables.
- Idiomas: etiquetado en en/zh, pero la documentación y receta están en inglés; no se documenta comportamiento con prompts en español.
- Al tratarse de un modelo de difusión no genera texto, código ni respuestas de chat; limitación de categoría, no un defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abbuibuibui/AliceKisaragi-Lora
- Model card en inglés (incluida en el repo): https://huggingface.co/abbuibuibui/AliceKisaragi-Lora/blob/main/README.md
- Model card en chino (referenciada como `./README_zh.md` en la model card): https://huggingface.co/abbuibuibui/AliceKisaragi-Lora/blob/main/README_zh.md
- Carpeta de pesos de la línea Pony (`autism_pony/`): https://huggingface.co/abbuibuibui/AliceKisaragi-Lora/tree/main/autism_pony
- Fichero recomendado E6 (`alice_kisaragi-000006.safetensors`): https://huggingface.co/abbuibuibui/AliceKisaragi-Lora/blob/main/autism_pony/alice_kisaragi-000006.safetensors
- Carpeta de muestras (`showcase_autism_pony/`): https://huggingface.co/abbuibuibui/AliceKisaragi-Lora/tree/main/showcase_autism_pony
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
