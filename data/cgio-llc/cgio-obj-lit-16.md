# cgio-llc/CGIO-OBJ-LIT-16

## Resumen

CGIO-OBJ-LIT-16 ("Object Lighting — 16×16") es un estimador neuronal de normales de superficie para sprites de pixel art de 16×16 píxeles desarrollado por CGIO LLC. A partir de un sprite en paleta arbitraria (estilo cel de 2 tonos, NES de 3 tonos, sombreado de 4 tonos o con contorno), predice normales en espacio de cámara, de modo que el pixel art plano reacciona a iluminación dinámica con la misma sensación de volumen que una malla 3D. El problema que resuelve es concretamente el relighting de sprites retro sin reconstruir geometría 3D explícita, algo útil en desarrollo de videojuegos, herramientas de arte y motores con luces dinámicas.

El modelo se distribuye en dos variantes: `base=32` con 910.947 parámetros (1,7 MB en FP16) y `base=24` con 513.291 parámetros (1,0 MB en FP16). La red es una U-Net residual de tres niveles (`KilnRelightUNet16`) con GroupNorm y activaciones SiLU, y el proyecto incluye un runtime propio en C11 sin dependencias con aproximadamente 4,5 ms por sprite (222 sprites/s en un hilo en Apple Silicon). Es relevante ahora por su enfoque de licencia MIT sobre código, pesos y generador de entrenamiento, su ejecución 100 % en cliente vía WASM y su entrenamiento íntegramente sintético y procedural, sin sprites raspados ni pesos externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net residual de 3 niveles (`KilnRelightUNet16`), 16×16 → 8×8 → 4×4 → 8×8 → 16×16, GroupNorm (8 grupos) + SiLU |
| Parámetros totales | 910.947 (`base=32`, variante principal); 513.291 (`base=24`, variante compacta) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 16×16 píxeles) |
| Tipos de cuantización | FP16 (pesos publicados); el runtime C11 usa FP16, con paridad verificada frente a FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (código, pesos, generador de entrenamiento y 10 props procedurales de demostración) |
| Formato de pesos | `.safetensors` y formato propio `.nn.cgio` |

## Arquitectura y entrenamiento

`KilnRelightUNet16` es una U-Net residual de tres niveles sobre una entrada de 16×16 píxeles con 6 canales: cinco canales one-hot de nivel de sombra (0 a 4) y un canal opcional de bloqueo de tinta oscura. La salida es una cabeza de 3 canales con normales en espacio de cámara, forzando componente `+Z` positivo mediante `softplus(z) + 0.05` y normalización unitaria. El modelo aplica equivarianza exacta a espejo horizontal: los sprites iluminados desde arriba-derecha se voltean antes de la inferencia y se invierte `-nx` a la salida, con un error máximo inferior a 1e-5.

El entrenamiento es 100 % sintético y procedural: 27 familias de props 3D generadas con un generador escrito en C11 puro (`src/cg_gen_props.c`) y rasterización ortotrófica exacta de mapas de normales. No se usan volcados de ROM, sprites raspados, mallas externas ni pesos preentrenados. El conjunto se divide en 19 familias de entrenamiento (`train_v2.bin`), 3 familias de ajuste (`tune_v2.bin`: `flared_bell`, `caged_lantern`, `goblet_chalice`) empleadas solo para selección de arquitectura e hiperparámetros, 2 familias heredadas selladas (`stemmed_flask`, `capped_chest`) y 3 familias duras selladas (`sculpted_skull`, `crystal_cluster`, `sanctuary_statue`) con 3.600 vistas no vistas usadas como evaluación one-shot.

## Capacidades

- Estimación de normales de superficie en espacio de cámara para sprites de pixel art de 16×16 píxeles.
- Relighting dinámico: los sprites planos reaccionan a luces móviles con volumen percibido de malla 3D.
- Independencia de paleta: acepta estilos cel de 2 tonos, NES de 3 tonos, sombreado de 4 tonos y sprites con contorno.
- Modo de bloqueo de tinta oscura (canal opcional de 1 bit) para marcar contornos y pliegues.
- Equivarianza exacta a espejo horizontal para iluminación desde arriba-derecha.
- Inferencia en CPU pura con runtime C11 sin dependencias (ISO C11, también compilado a WASM para ejecución en navegador).
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni audio.

## Casos de uso

- Motores de videojuegos 2D con iluminación dinámica: el modelo proporciona normales por sprite para que el shader aplique luces puntuales o direccionales en tiempo real sin esculpir geometría 3D.
- Herramientas de arte para desarrolladores de pixel art: previsualización interactiva de iluminación sobre sprites mientras se dibujan, con coste de 4,5 ms por sprite en CPU.
- Demos web y editores en navegador: el runtime C11 compilado a WASM permite inferencia 100 % en cliente sin backend y sin arranques en frío.
- Pipelinas de generación procedural de assets: integrar el modelo tras un generador de sprites para obtener mapas de normales coherentes y renderizar vistas con luz consistente.
- Rejugabilidad estética de catálogos retro: aplicar relighting a conjuntos de sprites existentes (por ejemplo, 2 tonos estilo cel) para escenas con ambientación día/noche o iluminación de velas.
- Prototipado rápido de entornos en game jams: sin GPU ni servicios externos, un portátil puede procesar cientos de sprites por segundo para iterar sobre atmósferas de luz.
- Validación de assets en CI/CD: comprobar la coherencia de normales de un lote de sprites generados mediante métricas de error de nivel de sombra y de ángulo.

## Benchmarks y rendimiento

Evaluación one-shot sobre familias de objetos no vistas, comparada con la línea base clásica ajustada (`cone0.75/1.0`). Las métricas son el error medio de nivel de sombra (`tier_err`, menor es mejor) y el error angular medio (`deg`) promediados en un anillo de 8 direcciones de luz.

### SEALED_V2 (familias duras no vistas: `sculpted_skull`, `crystal_cluster`, `sanctuary_statue`)

| Condición de entrada | Cone clásico (`tier_err` / `deg`) | CGIO-OBJ-LIT-16 3 semillas (`tier_err` / `deg`) | Reducción relativa |
| :--- | :---: | :---: | :---: |
| `clean_4shade` | 0.5929 / 26.74° | **0.4831** / **21.89°** | +18.5% |
| `nes_3shade` | 0.6289 / 28.31° | **0.5164** / **23.23°** | +17.9% |
| `cel_2shade` | 0.6643 / 30.51° | **0.5861** / **26.23°** | +11.8% |
| `ink_outer_unmarked` | 0.7230 / 35.74° | **0.5627** / **25.56°** | +22.2% |
| `ink_crease_unmarked` | 0.9317 / 46.52° | **0.6715** / **29.61°** | +27.9% |
| `ink_crease_locked` | 0.9317 / 46.52° | **0.6685** / **29.44°** | +28.3% |
| `eyes_clustered_unmarked` | 0.6223 / 28.02° | **0.5168** / **23.23°** | +17.0% |
| `right_lit_toggled` | 0.5884 / 26.57° | **0.4796** / **21.75°** | +18.5% |

### SEALED_LEGACY (familias no vistas: `stemmed_flask`, `capped_chest`)

| Condición de entrada | Cone clásico (`tier_err` / `deg`) | CGIO-OBJ-LIT-16 3 semillas (`tier_err` / `deg`) | Reducción relativa |
| :--- | :---: | :---: | :---: |
| `clean_4shade` | 0.5160 / 24.01° | **0.3693** / **17.27°** | +28.4% |
| `nes_3shade` | 0.5632 / 25.97° | **0.4130** / **19.29°** | +26.7% |
| `cel_2shade` | 0.6071 / 28.41° | **0.4732** / **22.23°** | +22.1% |
| `ink_outer_unmarked` | 0.6542 / 32.52° | **0.4516** / **21.42°** | +31.0% |
| `ink_crease_unmarked` | 0.7933 / 39.57° | **0.5055** / **23.32°** | +36.3% |
| `ink_crease_locked` | 0.7933 / 39.57° | **0.4786** / **22.24°** | +39.7% |

### Paridad del runtime C11 (`relight16_v2_fp16.nn.cgio`)

| Prueba | Resultado |
| :--- | :--- |
| FP16 frente a FP32 (test unitario C11) | 0.0084° medio / 0.0343° máximo de diferencia angular |
| C11 frente a PyTorch en `SEALED_V2` (3.600 vistas, semilla 202) | PyTorch FP32: `tier_err = 0.4819`; C11 FP16: `tier_err = 0.4818` (21.81°, 4,50 ms/sprite) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el runtime C11 (ejecución en CPU); en PyTorch, 1,7 MB de pesos en FP16 implican una huella de memoria de decenas de megabytes, muy inferior a 1 GB.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración; 222 sprites/s en un solo hilo en Apple Silicon.
- Opciones de despliegue: runtime propio en C11 (ISO C11, sin dependencias), compilación a WASM para navegador y pesos `.safetensors` para PyTorch.
- Latencia y throughput estimados: aproximadamente 4,5 ms por sprite (222 sprites/s en un hilo) en Apple Silicon; no se han publicado cifras para GPU.

## Comparativa con modelos similares

Se compara frente a la línea base clásica ajustada (`cone0.75/1.0`) usada por el autor. No se dispone de resultados de otros estimadores neuronales de normales para pixel art en la información proporcionada.

| Modelo | Parámetros | Contexto / entrada | Rendimiento (`SEALED_V2`, `clean_4shade`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CGIO-OBJ-LIT-16 (`base=32`) | 910.947 | Sprite 16×16 | `tier_err` 0.4831 / 21.89° | MIT | Hugging Face (pesos y demo Space) |
| CGIO-OBJ-LIT-16 (`base=24`) | 513.291 | Sprite 16×16 | no disponible | MIT | Hugging Face (pesos) |
| Cone clásico (`cone0.75/1.0`) | no disponible | Sprite 16×16 | `tier_err` 0.5929 / 26.74° | no disponible | Línea base del proyecto |
| Otros estimadores de normales para pixel art | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluación se ha realizado únicamente sobre familias de props sintéticas 3D procedurales; la generalización a sprites artesanales reales no está cuantificada.
- La entrada está fija a 16×16 píxeles; los sprites de mayor resolución requerirían redimensionado o entrenamiento adicional.
- El error angular medio ronda los 17°–30° en las condiciones evaluadas: las normales son aproximaciones, no reconstrucción geométrica exacta.
- El modelo no es un modelo de lenguaje: no dispone de capacidades de generación de texto, razonamiento lingüístico ni tool calling.
- El aviso de licencia del autor distingue entre la licencia MIT de código, pesos y generador de props, y los recursos de marca o personajes propietarios mostrados en la previsualización del Space interactivo.
- El repo pesa 0,0 GB según la metadata de Hugging Face, aunque el autor declara pesos de 1,7 MB y 1,0 MB; puede haber incoherencia en la metadata de la plataforma.
- Registro muy reciente (creado el 2026-12-29) y sin descargas ni likes: no hay evidencia externa de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cgio-llc/CGIO-OBJ-LIT-16
- Demo interactiva (Space): https://huggingface.co/spaces/cgio-llc/CGIO-OBJ-LIT-16
- Informe de evaluación: `eval_report_v2.json` (referenciado en la model card del repositorio)
- Código del generador procedural: `src/cg_gen_props.c` (referenciado en la model card del repositorio)
