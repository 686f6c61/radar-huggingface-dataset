# Bansal123/sixteen-suns

## Resumen

sixteen-suns es un modelo generativo de imagenes pixel art de 16x16 pixeles condicionado por texto, desarrollado por Bansal123 y publicado bajo licencia MIT. Se trata de un transformer de 20,09 millones de parametros con arquitectura de prediccion de tokens enmascarados (masked-token transformer) denominada TesseraMini, con anchura 320, profundidad 9 y 5 cabezas de atencion, que representa cada sprite como 256 tokens de paleta sobre un espacio de 4096 colores.

El modelo combina un codificador de texto congelado CLIP ViT-B/32 con el transformer generador, de modo que la unica parte entrenada es el decodificador de tokens. Se distribuye en dos variantes: un modelo base entrenado sobre 1.405.308 sprites del dataset publico pixel-art-atlas-1.4m (CC0-1.0) y un fine-tune especializado en planetas solares (planetas con o sin anillos, en distintas paletas).

Su relevancia practica es acotada pero clara: es un ejemplo reproducible y ligero de generacion condicionada por texto completamente autocontenido en el repositorio (pesos, codigo de inferencia y entrenamiento, paleta y caches de tokens), que se ejecuta en CPU y se entrena o afina en una GPU de portatil con 6 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tokens enmascarados (TesseraMini), anchura 320, profundidad 9, 5 cabezas |
| Parametros totales | 20,09 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de 256 tokens de sprite en 16 pasos de enmascarado) |
| Tipos de cuantizacion | no disponible; los checkpoints son ficheros .pt de PyTorch |
| Idiomas soportados | no disponibles; condicionamiento textual en ingles segun los ejemplos de prompt |
| Licencia | MIT (pesos y model card); datos base CC0-1.0 |
| Formato de pesos | .pt (state dict de PyTorch, usar la clave `ckpt["ema"]`) |

## Arquitectura y entrenamiento

TesseraMini es un transformer sobre secuencias de 256 tokens de paleta (la rejilla de 16x16 pixeles), condicionado por embeddings de texto obtenidos de las torres CLIP ViT-B/32 congeladas de `openai/clip-vit-base-patch32`. La generacion sigue un esquema de prediccion de tokens enmascarados: se parte de una secuencia completamente enmascarada y se desenmascara iterativamente hasta completarla en 16 pasos. El mismo modelo sirve como base general y como punto de partida del fine-tune de planetas.

El modelo base se entreno con 1.405.308 sprites del dataset `Angais/pixel-art-atlas-1.4m` (CC0-1.0, sprites sinteticos generados por IA). El fine-tune de planetas (planets-v3, paso 14000) usa 135 sprites de planetas solares (8 planetas dibujados a mano x 9 variantes de color x estado de anillo) procedentes de `planet-lab/solar/`, mas un 15 % de replay de la cache v2 (22.570 filas). La receta documentada del fine-tune: inicializacion EMA desde el checkpoint base, AdamW nuevo, batch 128 (64 x 2), LR 4e-5 con warmup de 300 pasos y decaimiento coseno hasta 1e-6, EMA 0.999 y un pico de VRAM de aproximadamente 3,7 GB en una RTX 4050 Laptop de 6 GB.

## Capacidades

- Generacion de sprites pixel art de 16x16 condicionada por texto, muestreada en 16 pasos de enmascarado.
- Generacion de planetas: prompts con el formato `[colour] [ringed] planet` (por ejemplo `red ringed earth`, `gold jupiter`, `ringed saturn`), con control de color y de presencia de anillo.
- Generacion de sprites generales con el modelo base: hongos, pulpos, peces, flores, botellas y armas (8 muestras por prompt en la model card).
- Modelo de texto congelado CLIP ViT-B/32, descargado en la primera ejecucion (unos 600 MB).
- No dispone de soporte documentado de tool calling ni de agentes.
- El autor advertiza de que la calidad varia segun el prompt.

## Casos de uso

- Generacion de assets para prototipos de videojuego indie: dado que la salida es un sprite de 16x16 sobre una paleta fija de 4096 colores, los resultados se pueden integrar directamente en tilesets y hojas de sprites sin postproceso de escalado.
- Creacion de iconos y pictogramas retro para interfaces: el modelo base cubre categorias genericas (hongos, peces, flores, botellas, armas) con 256 tokens por imagen, lo que permite lote de iconos pequenos en CPU.
- Experimentacion docente con modelos generativos condicionados: el repositorio incluye pesos, codigo de inferencia (`planet-lab/tools/webui.py`), codigo de entrenamiento y constructores de dataset, por lo que es un case de estudio completo y ejecutable en un portatil.
- Investigacion sobre prediccion de tokens enmascarados: la formulacion de 256 tokens en 16 pasos es un banco de pruebas ligero para estudiar el numero de pasos de desenmascarado frente a la calidad.
- Fine-tuning rapido sobre un dominio visual concreto: con 135 sprites y una RTX 4050 Laptop de 6 GB se puede reproducir el fine-tune de planetas, un coste muy bajo para validar pipelines de adaptacion.
- Generacion offline en entornos sin GPU: la inferencia funciona en CPU, util para demos locales servidas en `http://127.0.0.1:7860`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: soportada explicitamente; un modelo de 20,09 M de parametros no requiere acelerador.
- Entrenamiento (fine-tune de planetas): pico de unos 3,7 GB de VRAM con batch 128 (64 x 2), segun la model card, ejecutado en una RTX 4050 Laptop con 6 GB.
- GPU consumer: cabe con holgura en cualquier GPU consumer con 6 GB o mas de VRAM para entrenamiento; la inferencia es trivial en VRAM.
- Opciones de despliegue: interfaz web propia (`planet-lab/tools/webui.py`, puerto 7860) y scripts de inferencia del repositorio; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Entorno documentado: Python 3.13, PyTorch 2.7.1+cu118 (CUDA 11.8), numpy 2.2.6, Pillow 12.0.0 y transformers 5.3.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sixteen-suns | 20,09 M | sprite de 256 tokens en 16 pasos | CLIP ViT-B/32 congelado, texto en ingles | MIT (datos base CC0-1.0) | Hugging Face + GitHub |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- La calidad de la generacion varia segun el prompt; el autor lo indica de forma explicita.
- La resolucion queda fijada en 16x16 pixeles y la paleta en 4096 colores; no hay soporte de resoluciones mayores.
- Los idiomas soportados no estan documentados; los prompts de ejemplo estan en ingles y el tokenizador de texto proviene de CLIP, por lo que el castellano no esta verificado.
- Posible sesgo derivado del dataset base, compuesto de sprites sinteticos generados por IA (CC0-1.0); no se han publicado analisis de sesgos.
- La ficha del repositorio no documenta evaluaciones de alucinacion ni de fidelidad prompt-imagen, solo muestras visuales.
- El fine-tune de planetas esta entrenado sobre un conjunto muy pequeno (135 sprites), por lo que la variedad de combinaciones fuera de ese dominio puede degradarse.
- Para reconstruir la cache v2 de planetas hace falta la cache de tokens raiz del atlas de origen, que no esta incluida en el repositorio.
- Licencia MIT en pesos y model card y CC0-1.0 en los datos base: uso comercial permitido, con la obligacion de conservar el aviso de copyright y la licencia MIT en redistribuciones de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Bansal123/sixteen-suns
- Repositorio de codigo y documentacion: https://github.com/Banshal-Yadav/sixteen-suns
- Dataset base: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
