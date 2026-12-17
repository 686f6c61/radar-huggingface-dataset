# DeVilDoNia/HaDeS-MOSS-Edit

## Resumen

HaDeS-MOSS-Edit es un LoRA de edicion de imagen desarrollado por DeVilDoNia (HaDeS) para el modelo base OpenMOSS-Team/MOSS-Image-SFT. Su primera version publica, Anime2Photo SFT v0.1, convierte dibujos anime o caricaturas en fotografias de accion real manteniendo personas, pose, encuadre y ropa del dibujo original. El adaptador pesa 18,6 MB y se distribuye en formato safetensors para su uso en ComfyUI mediante el flujo de trabajo HaDeS_MOSS_Anime_to_Photo.json.

El LoRA se entrena sobre un adaptador previo de edicion ("Moss Edit Anime2Real v2.0 - SFT" de poke7887) y se mezcla con un LoRA de rango 8 extraido del checkpoint MOSS-Image SFT y con Bulle d'Encre Preview 2 a escala 0,1, fusionandose a rango 4. Esta pensado para el pipeline de edicion de MOSS-Image, que combina mapas de profundidad (Depth Anything v2), un potenciador de prompts basado en Qwen y el modelo base con adaptadores de control.

Su relevancia actual es limitada pero especifica: es una version beta (v0.1) con cero descargas y cero likes en el momento de la consulta, orientada a un flujo muy concreto (anime a foto) dentro del ecosistema ComfyUI y MOSS-Image. No es un modelo autonomo, sino un componente que requiere el modelo base, el codificador de texto Qwen3.5, el VAE Flux2 y varios LoRA auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image-SFT; rango final 4 |
| Parametros totales | No disponible (peso del archivo: 18,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-to-image |
| Libreria | ComfyUI |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| SHA256 | 3d6bba8d1bdc41f115a146c34cdb1f62f57ef4904cc7d339fcced18f2e5773c3 |

## Arquitectura y entrenamiento

Se trata de un LoRA de edicion de imagen, no de un modelo completo. El adaptador se entrena a partir de "Moss Edit Anime2Real v2.0 - SFT" de poke7887 (cuyo licencia permite derivados bajo otra licencia) mediante ejecuciones de entrenamiento mixtas: SFT x 0,1 y Base x 1,0. Posteriormente se mezcla con un LoRA de rango 8 extraido del checkpoint MOSS-Image SFT (para estabilidad en anime) y con Bulle d'Encre Preview 2 como LoRA a 0,1, y se fusiona a rango 4 usando las herramientas de LoRA de HaDeS MOSS Suite.

El flujo de inferencia recomendado encadena varias etapas: MOSS Depth Map extrae la profundidad del dibujo (pose y encuadre), un Prompt Enhancer basado en Qwen describe el dibujo como fotografia de accion real, se aplica el texto con el dibujo como referencia de edicion (formato Moss-Image-Edit, 0,75 MP), se muestrea con MOSS-Image SFT, el adaptador de control y este LoRA a 1,0 con Turbo Faithful v0.1 (8 pasos, CFG 3), y se hace una segunda pasada a denoise 0,3 con Turbo v0.7 (2 pasos). Requiere HaDeS MOSS Suite 1.0.3 o superior; con 1.0.2 el componente embedder de este LoRA se descarta junto al adaptador de control y la ejecucion falla con "shapes do not fit this model".

## Capacidades

- Edicion de imagen image-to-image: transforma dibujos anime o caricaturas en fotografias de accion real.
- Preservacion de identidad visual: mantiene personas, pose, encuadre y ropa del dibujo original.
- Control de profundidad: el flujo integra mapas de profundidad (Depth Anything v2 ViT-L) para fijar pose y encuadre.
- Generacion asistida de prompts: el Prompt Enhancer basado en Qwen describe la escena como fotografia.
- Integracion con ComfyUI: se usa como nodo dentro de un flujo de trabajo JSON.
- Compatibilidad con MOSS Multi-LoRA: se combina con adaptadores de control y LoRA turbo.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de imagen).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Conversion de storyboards anime a fotografia de referencia: un estudio puede pasar bocetos o dibujos de personajes a imagenes fotograficas para presentaciones de proyecto, manteniendo pose y vestuario gracias a la preservacion de encuadre y ropa del LoRA.
- Previsualizacion de vestuario y caracterizacion: a partir de un diseno de personaje en anime, generar una version fotografica para evaluar como quedaria el vestuario en accion real antes de producirlo.
- Creacion de material de marketing para adaptaciones: convertir ilustraciones promocionales en imagenes fotorrealistas para campanas de lanzamiento de una adaptacion live-action.
- Prototipado de escenas para produccion audiovisual: usar el flujo con mapa de profundidad para obtener composiciones coherentes en pose y encuadre que sirvan de guia a equipos de fotografia.
- Generacion de assets para videojuegos o experiencias interactivas: producir variantes fotograficas de personajes 2D manteniendo la identidad del diseno original.
- Flujos creativos en ComfyUI: artistas que ya trabajan con MOSS-Image pueden anadir este LoRA a su pipeline para tareas de edicion anime-a-foto sin cambiar de herramienta, siempre que instalen HaDeS MOSS Suite 1.0.3+ y los modelos auxiliares (control de color-profundidad, dos LoRA turbo, Depth Anything v2 y el stack MOSS-Image).

## Benchmarks y rendimiento

El autor publica mediciones sobre 6 referencias anime y caricatura con personajes claramente adultos, semillas 1200 y 1201, dos figuras por imagen. Las metricas miden fidelidad (no realismo): correlacion de profundidad (depth r) y distancia de color CIELAB a 32 px (dE).

| Configuracion | depth r (media / min) | dE (media) |
|---|---|---|
| Flujo final | 0,981 / 0,953 | 16,2 |
| Sin LoRA de edicion ni referencia de edicion (3 descripciones) | 0,976-0,978 (medias) | 19,5-21,0 |

Observaciones del autor: sin el LoRA de edicion hubo diferencia clara en 3 de los 6 dibujos (el cartoon plano seguia siendo cartoon 3D y los ojos anime seguian siendo anime); en los otros 3, la descripcion y la profundidad ya daban un resultado casi fotografico. Con Turbo SFT v1.0 a CFG 1 en lugar de Turbo Faithful a CFG 3, los colores quedan algo mas fieles (dE 14,7) pero las caras parecen munecas. Unas 180 imagenes con el flujo final no produjeron fallos; algunas parecen mas un render 3D que una foto (valoracion del autor por inspeccion visual).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un adaptador de edicion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base MOSS-Image-SFT, del codificador de texto Qwen3.5, del VAE Flux2 y de Depth Anything v2 ViT-L.
- GPU recomendadas: no disponible. El pipeline completo (modelo base + control + LoRA turbo + Depth Anything ViT-L) sugiere GPUs con VRAM holgada, pero el autor no publica cifras.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI con HaDeS MOSS Suite 1.0.3 o superior (ComfyUI Manager / Comfy Registry). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput: no disponibles. El flujo usa 8 pasos con CFG 3 (Turbo Faithful v0.1) mas una segunda pasada de 2 pasos a denoise 0,3 (Turbo v0.7).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HaDeS-MOSS-Edit (Anime2Photo SFT v0.1) | LoRA de edicion sobre MOSS-Image-SFT | No disponible (18,6 MB) | No disponible | depth r 0,981 / dE 16,2 en 6 referencias | Apache 2.0 | Hugging Face, 0 descargas |
| Moss Edit Anime2Real v2.0 - SFT (poke7887) | LoRA de edicion base del entrenamiento | No disponible | No disponible | No disponible | Permite derivados bajo otra licencia | Civitai |
| Bulle d'Encre Preview 2 (DeVilDoNia) | LoRA auxiliar mezclado a 0,1 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de edicion de imagen de proposito general (por ejemplo, adaptadores sobre modelos de difusion tipo Flux o SDXL), ya que la informacion proporcionada no incluye sus metricas en el mismo protocolo.

## Limitaciones y advertencias

- Version beta (v0.1): primera version publica, con cero descargas y cero likes en el momento de la consulta.
- Dependencia estricta de version: requiere HaDeS MOSS Suite 1.0.3 o superior; con 1.0.2 el LoRA falla con "shapes do not fit this model".
- Dependencias multiples: necesita el modelo base MOSS-Image-SFT, Qwen3.5 como codificador de texto, VAE Flux2, Depth Anything v2 ViT-L, el adaptador moss-color-depth-control y dos LoRA turbo; este LoRA y el adaptador de control deben descargarse manualmente.
- Proporciones deformadas: una caricatura muy deformada (cabeza grande, cuerpo corto) conserva sus proporciones porque el mapa de profundidad las mantiene.
- Errores de color en el prompt: Qwen tiende a describir el pelo gris-lavanda como azul palido; conviene revisar la descripcion y corregir el termino de color.
- Copia fiel de defectos: reproduce el dibujo con fidelidad, incluidos sus fallos.
- Riesgo de alucinacion visual: algunas imagenes parecen mas un render 3D que una fotografia (valoracion del autor).
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento se limita a referencias de personajes adultos y el dominio anime/caricatura.
- Licencia: Apache 2.0, igual que MOSS-Image; el autor agradece atribucion a HaDeS (DeVilDoNia). El modelo derivado de poke7887 permite derivados bajo otra licencia segun la model card.
- Uso comercial: permitido por Apache 2.0, pero el autor no documenta garantias de calidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Edit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Suite de herramientas: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Adaptador de control de color-profundidad: https://huggingface.co/darask0/MOSS-Image-color-depth-control
- LoRA turbo: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- Stack MOSS-Image en Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA base en Civitai: https://civitai.com/models/3009913?modelVersionId=3418510
- Bulle d'Encre: https://huggingface.co/DeVilDoNia/Bulle-d-Encre
- Tutoriales: https://www.youtube.com/@Devildonia
