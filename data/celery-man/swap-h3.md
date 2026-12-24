# celery-man/swap-h3

## Resumen

swap-h3 es un conjunto de dos adaptadores LoRA para el modelo de vídeo MiniMax H3, orientados a la edición de vídeo mediante sustitución de personaje (character swap) y de rostro (face swap). Lo publica el usuario celery-man en Hugging Face con la librería `diffusion-single-file` y el pipeline `video-to-video`; el peso se reparte en dos ficheros safetensors de rango 32 que se aplican sobre la variante ref2va de MiniMax H3 (relación `adapter`).

El problema que resuelve es concreto: dado un vídeo con un sujeto y una imagen de referencia, sustituir la identidad (cuerpo completo o solo la cara) manteniendo movimiento, encuadre, iluminación y fondo. `swap_h3_v33.safetensors` hace el swap de sujeto completo —incluidos pasos de persona a animal— pero exige un «guide video» generado por una herramienta de preprocesado del autor que todavía no se ha publicado; `swap_h3_v4s.safetensors` hace swap solo de rostro y trabaja directamente sobre el clip original.

Es relevante porque, aunque MiniMax H3 ya genera vídeo a partir de imagen de referencia, los adaptadores específicos de identidad reducen el coste de edición: con 0,6 GB de repo no hay que reentrenar ni desplegar el modelo base completo, y la licencia comunitaria de MiniMax H3 permite el uso fuera de la UE, Reino Unido, Corea del Sur y EE. UU. (lo que en la práctica puede restringir su despliegue en escenarios europeos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre MiniMax H3, variante ref2va; adaptador de difusión para vídeo (`diffusion-single-file`) |
| Parametros totales | No disponible (adaptadores LoRA; no se declaran parámetros del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; ventana de generación documentada: hasta 73 frames a 24 fps por ventana |
| Tipos de cuantizacion | No disponible (ficheros safetensors; no se mencionan GGUF ni FP8) |
| Idiomas soportados | Inglés (`language: en` en la model card) |
| Licencia | MiniMax H3 Community License Agreement (`license: other`, `license_name: minimax-h3-community-license-agreement`) |
| Formato de pesos | safetensors (`swap_h3_v33.safetensors`, `swap_h3_v4s.safetensors`) |
| Tamano del repo | 0,6 GB |
| Rank del LoRA | 32 (ambos adaptadores) |
| Checkpoint | v3.3 = paso 1.400 del entrenamiento |
| Fuerza recomendada | 1,0 en ambos adaptadores |

## Arquitectura y entrenamiento

Ambos ficheros son LoRA de rango 32 entrenados «from scratch», partiendo de un LoRA vacío sobre MiniMax H3 ref2va, sin reutilizar ni fusionar adaptadores existentes. El autor indica que los datos de entrenamiento son propios. `swap_h3_v33.safetensors` se entrenó únicamente con «guide videos» generados por una herramienta de preprocesado del autor (no liberada), de ahí que pasarle un clip crudo como `Video 1` dé resultados pobres. `swap_h3_v4s.safetensors` se entrenó para operar sobre clips sin preprocesar, cambiando solo la identidad facial y preservando pelo, ropa, cuerpo, pose y fondo.

Los adaptadores se usan dentro de pipelines de difusión para vídeo (el autor cita ComfyUI y la etiqueta ref2va) mediante prompts literales: para v3.3, `Swap the person in <Video 1> with the character in <Picture 1>.`; para v4s, una instrucción larga de reemplazo de identidad facial preservando el resto de elementos. No se documentan detalles del dataset (número de clips, composición), técnicas de optimización ni uso de RLHF/DPO.

## Capacidades

- Sustitución de sujeto completo en vídeo (v3.3): el sujeto del clip pasa a ser el de la imagen de referencia, manteniendo movimientos y timing.
- Casos de persona a animal (v3.3): los ejemplos muestran una bailarina convertida en golden retriever y un gato en un pasillo convertido en el mismo perro.
- Sustitución solo de rostro sobre clip crudo (v4s), conservando pelo, ropa, cuerpo, pose y fondo.
- Respeto del encuadre, la iluminación y el movimiento de cámara del clip original.
- Integración con ComfyUI y librería `diffusion-single-file`; pipeline `video-to-video`.
- No soporta swap en animales con v4s (solo v3.3).
- No se documentan tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües (la card declara únicamente inglés).

## Casos de uso

- Producción de vídeos musicales cortos: sustituir al intérprete de un clip por otra persona o personaje usando un plano medio o primer plano mirando a cámara, que es exactamente el dominio validado por el autor.
- Prototipos de contenido de marca o campañas: reemplazar el sujeto de un spot existente por una mascota o personaje de marca conservando la coreografía, luz y cámara del material original, sin rodar de nuevo.
- Anonimización creativa de clones en redes sociales: usar v4s sobre clips crudos para cambiar solo la cara y mantener identidad de vestuario y cuerpo, útil para publicar variantes de un mismo contenido sin volver a grabar.
- Previsualización de casting o selección de talento: aplicar la cara de un candidato sobre un clip de referencia para evaluar encaje estético antes del rodaje.
- Edición de contenido para doblaje o localización: v3.3 conserva las formas de la boca del original, de modo que se puede sustituir al actor manteniendo el esquema labial del clip base como referencia de sincronía.
- Efectos personaje a mascota para publicidad: los ejemplos del propio repo cubren el paso de persona a perro y de gato a perro, aplicable a piezas cortas de animación o branding.
- Flujos de trabajo en ComfyUI para editores técnicos: apegar los LoRA a un pipeline existente de MiniMax H3 ref2va y ejecutar swaps por lotes sobre clips de hasta 73 frames por ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas cualitativas anecdóticas: en 5 planos difíciles donde H3 sin adaptador dejaba la cara intacta, v4s solo la cambió en 2 de ellos.

## Requisitos de hardware

- Los pesos de los adaptadores ocupan 0,6 GB en total; el requisito real de VRAM lo determina el modelo base MiniMax H3 y el pipeline de difusión para vídeo, datos no disponibles en la información proporcionada.
- GPU recomendada: no disponible. No hay datos de VRAM, modelos de GPU (A100, H100, RTX 4090) ni si cabe en GPU de consumo.
- Opciones de despliegue: ComfyUI (mencionado en la card) y cualquier runtime que cargue adaptadores safetensors sobre MiniMax H3; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (son modelos de difusión, no de lenguaje).
- Latencia y throughput: no disponibles; la ventana de generación documentada es de hasta 73 frames a 24 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swap-h3 (v3.3 y v4s) | LoRA de swap de sujeto y de rostro sobre MiniMax H3 | 0,6 GB (adaptadores) | 73 frames a 24 fps por ventana | MiniMax H3 Community License (restricciones territoriales) | Hugging Face, libre descarga |
| MiniMax H3 ref2va | Modelo base de vídeo a partir de imagen de referencia | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Otros adaptadores de face swap para modelos de vídeo | No disponibles en la búsqueda realizada | No disponible | No disponible | No disponible | No disponible |

La card afirma que los dos LoRA se entrenaron desde cero sin fusionar adaptadores existentes, de modo que no hay un tercero comparable identificado en la información disponible.

## Limitaciones y advertencias

- v3.3 no funciona bien con caras pequeñas, lejanas, de perfil o mal iluminadas: la cara puede no cambiar.
- v3.3 conserva el contorno del pelo original en intérpretes con pelo largo.
- v3.3 pierde fiabilidad de parecido con intérpretes mujeres.
- v3.3 prioriza la identidad sobre la sincronía labial y de parpadeo: la boca y los ojos no siguen con precisión al original.
- v3.3 exige como entrada un guide video del preprocesado del autor; esa herramienta no está publicada, por lo que hoy solo v4s es usable directamente con clips crudos.
- v4s sincroniza peor los labios que H3 sin adaptador, no funciona con animales y en una prueba cambió el género de una bailarina.
- Riesgo legal derivado de la licencia: uso y redistribución permitidos solo fuera de la UE, Reino Unido, Corea del Sur y Estados Unidos; prohibido suplantar a personas reales sin consentimiento y obligatorio etiquetar el material como generado por IA. Cualquier transferencia hereda la misma licencia.
- Riesgo evidente de uso indebido para deepfakes: sin consentimiento explícito, ni el swap de cuerpo ni el de cara son admisibles dentro de la política de uso aceptable de la licencia.
- El autor no documenta sesgos demográficos, composición del dataset ni evaluación cuantitativa, por lo que no hay datos para valorar sesgos sistemáticos.
- En producción conviene verificar la vigencia del checkpoint: v3.3 corresponde al paso 1.400 y se publica sin herramientas de preprocesado, lo que sugiere un estado experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/celery-man/swap-h3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Ejemplo de swap (persona a golden retriever): https://huggingface.co/celery-man/swap-h3/resolve/main/examples/dog.mp4
- Ejemplo de swap (gato a golden retriever): https://huggingface.co/celery-man/swap-h3/resolve/main/examples/catdog.mp4
- Licencia y política de uso: `LICENSE` y `NOTICE` en el propio repositorio
