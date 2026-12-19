# KnighTec/Buffer2RGB-FLUX2-Klein-4B

## Resumen

Buffer2RGB es un LoRA de rango 128 entrenado sobre el modelo base FLUX.2 Klein Base 4B de Black Forest Labs, publicado por el usuario KnighTec. Su funcion es convertir capturas de pantalla de videojuegos en imagenes de aspecto fotografico mediante un proceso de renderizado inverso: a partir de mapas estimados de albedo, normales de superficie e irradiancia, junto con una descripcion textual, el modelo reconstruye la escena como si fuera una fotografia real.

El proyecto es experimental y esta orientado a la investigacion en neural rendering e inverse rendering aplicado a graficos de videojuegos. El entrenamiento combino 10.000 fotografias reales del dataset pexels-10k-manifest con 882 capturas de pantalla de juegos del dataset game-screenshots. La release incluye los pesos EMA del paso 10.000 y codigo de inferencia.

Su relevancia radica en que propone un puente entre los buffers de renderizado tipicos de un motor de juego (G-buffer) y la imagen final fotorrealista, lo que abre la puerta a pipelines de mejora visual de capturas sin necesidad de re-renderizar la escena original. El repositorio ocupa 0,8 GB y se distribuye como adaptador LoRA compatible con la libreria diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 4B (modelo de difusion) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16; mapas internos en FP16) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio diffusers, 0,8 GB) |

## Arquitectura y entrenamiento

Buffer2RGB es un adaptador LoRA de rango 128 acoplado al modelo de difusion FLUX.2 Klein Base 4B. El pipeline es de imagen a imagen (image-to-image): el modelo recibe como entrada tres mapas alineados de 1920 x 1072 en PNG RGB de 8 bits (albedo en sRGB, normales que codifican XYZ en espacio de camara de [-1, 1] mapeado a 0-255, e irradiancia en sRGB tras tone mapping) mas un prompt textual, y genera una imagen fotorrealista de la escena.

El entrenamiento utilizo 10.000 fotografias reales y 882 capturas de pantalla de videojuegos. La release corresponde a los pesos EMA del paso 10.000. El flujo de inferencia documentado emplea CFG 24, 50 pasos Euler, shift 4,63 y semilla 42 por defecto, con un prompt positivo de tipo fotografico y un prompt negativo que describe un render por ordenador. Internamente el flujo de captura de pantalla usa mapas en FP16, por lo que reutilizar los PNG de 8 bits exportados puede alterar el resultado. No se documentan detalles sobre la composicion exacta del dataset, el esquema de entrenamiento (RLHF, DPO u otros) ni innovaciones tecnicas adicionales.

## Capacidades

- Renderizado inverso de capturas de juego a imagen fotorrealista a partir de albedo, normales e irradiancia.
- Generacion de imagen a partir de mapas de buffer existentes (modo `--buffers-only`) o desde una captura completa con estimacion automatica de mapas.
- Descripcion automatica de la escena (captioning) para construir el prompt positivo, con opcion de sobrescribirla manualmente mediante `--prompt`.
- Control de fidelidad frente a estilizacion mediante el parametro CFG (por defecto 24; se sugiere 10 si caras o texturas cambian demasiado, y 1 para desactivar guidance).
- Recorte centrado automatico a 1920 x 1072; entradas menores requieren `--allow-upscale`.
- Salida de artefactos por ejecucion: `result.png`, el recorte de entrada, tres mapas y `settings.json`.
- Capacidades multilingues: no disponibles (los ejemplos de prompt estan en ingles).

## Casos de uso

- Mejora de capturas para prensa y marketing de videojuegos: a partir de una captura con HUD oculto, el modelo reconstruye la escena con aspecto fotografico, util para materiales promocionales sin re-renderizar el motor.
- Prototipado de look fotografico en produccion: los equipos de arte pueden evaluar rapidamente como se veria una escena con materiales e iluminacion realistas antes de invertir en assets definitivos.
- Investigacion en neural rendering e inverse rendering: el pipeline permite experimentar con la relacion entre G-buffers y fotografia real usando un modelo de difusion como decodificador.
- Reconstruccion de escenas a partir de buffers existentes: si un motor ya exporta albedo, normales e irradiancia, se pueden generar imagenes fotorrealistas sin pasar por la captura completa.
- Generacion de variaciones controladas: ajustando el prompt y el CFG se pueden producir distintas interpretaciones fotograficas de la misma escena para explorar direcciones de arte.
- Creacion de datasets sinteticos fotorrealistas: las salidas pueden servir como pares captura-fotografia para entrenar otros modelos de mejora o de dominio.
- Demostraciones tecnicas de difusion condicionada por mapas: util para articulos y charlas sobre control espacial en modelos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 y driver compatible con CUDA 13; probado en una H200.
- La primera ejecucion descarga aproximadamente 80 GB de pesos (modelo base y dependencias del pipeline).
- El repositorio del adaptador ocupa 0,8 GB; el grueso del consumo proviene del modelo base FLUX.2 Klein Base 4B y del pipeline de estimacion de mapas.
- No se documenta si cabe en GPU de consumo (por ejemplo RTX 4090); el requisito explicito es BF16 y CUDA 13, lo que sugiere GPUs de datacenter o gama alta.
- Despliegue mediante el codigo de inferencia incluido (`setup.sh` e `inference.py`) con entorno gestionado por uv; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto, no aplicables directamente a este pipeline de difusion).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal, sin garantias de estabilidad ni soporte.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar antes de integrarlo en produccion.
- Requiere mapas alineados de 1920 x 1072 en 8 bits; entradas de otra resolucion necesitan `--allow-upscale` y pueden degradar el resultado.
- El flujo interno usa mapas FP16, por lo que reutilizar los PNG de 8 bits exportados puede cambiar la salida respecto a la ejecucion original.
- Se recomienda ocultar el HUD en las capturas; su presencia puede confundir la estimacion de mapas y el captioning.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede inventar detalles no presentes en los buffers, especialmente en caras y texturas; el autor sugiere bajar el CFG a 10 en esos casos.
- Dependencia fuerte del modelo base FLUX.2 Klein Base 4B y de su licencia, no detallada aqui.
- Idiomas soportados no disponibles; los ejemplos y prompts documentados estan en ingles.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KnighTec/Buffer2RGB-FLUX2-Klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de fotografias: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de juegos: https://huggingface.co/datasets/KnighTec/game-screenshots
- Documentacion de uv: https://docs.astral.sh/uv/
