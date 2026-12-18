# gaebalja626/Kor_HandWriting_Generator

## Resumen

Kor_HandWriting_Generator es un modelo de síntesis de escritura manuscrita desarrollado por el usuario gaebalja626. Se trata de un modelo generativo de flujo latente (latent flow matching) de 76,4 millones de parámetros que, a partir de una única línea de escritura de referencia, genera nuevas líneas manuscritas en coreano, inglés y fórmulas matemáticas con el estilo caligráfico de esa referencia. El modelo combina un VAE preentrenado y congelado (stabilityai/sd-vae-ft-mse) con un UNet latente condicionado por tokens de estilo y de carácter.

Su relevancia práctica radica en la generación de datos sintéticos para entrenar modelos de OCR de escritura manuscrita. Los autores señalan que los corpus públicos de escritura coreana disponibles son mayoritariamente apuntes escolares y carecen de terminología universitaria, inglés y fórmulas, por lo que este generador cubre un hueco en la aumentación de datos. El modelo admite hasta 24 caracteres por línea y un vocabulario de 11.395 glifos (sílabas hangul, letras latinas, dígitos y símbolos matemáticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet latente con flow matching, condicionado por cross-attention sobre tokens de estilo (14) y tokens de caracter; VAE congelado sd-vae-ft-mse |
| Parametros totales | 76,4 millones (generador) + VAE congelado no entrenado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a 24 caracteres por línea) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp16 |
| Idiomas soportados | coreano (hangul), inglés (ko, en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos EMA, fp16, 153 MB; repositorio de 0,5 GB) |

## Arquitectura y entrenamiento

El pipeline consta de cinco etapas descritas por el autor: (1) la línea de referencia se codifica con el VAE y un pequeño encoder convolucional extrae 14 tokens de estilo; (2) cada carácter se combina con su embedding y con una imagen de glifo impreso de 32 x 32 px, de modo que el modelo conoce la forma aproximada incluso de caracteres raros en el corpus; (3) se proporciona la posición prevista de cada carácter en la línea (obtenida mediante CTC forced alignment en entrenamiento y estimada con anchuras medias en generación), lo que evita duplicaciones y omisiones; (4) un UNet latente aplica cross-attention sobre tokens de carácter y estilo en cada bloque; (5) se muestrea el latente con Euler o Heun en 10-20 pasos y se decodifica con el VAE.

El entrenamiento emplea flow matching (predicción de velocidad entre ruido y latente real), una pérdida contrastiva de estilo con peso 0,1 que discrimina si dos líneas pertenecen al mismo escritor, y CFG con un 10 % de probabilidad de eliminar las condiciones. Se optimizó con AdamW (lr 1e-4, warmup 1.000 pasos, batch 128, pesos EMA) durante 52.000 pasos en tres fases: 32.000 pasos base, 38.000 con mayor peso de palabras inglesas y símbolos, y 52.000 añadiendo la condición de posición de carácter inicializada a cero. El corpus de entrenamiento son 507.359 líneas de escritura real: 438.642 de apuntes escolares de AI Hub (primaria, secundaria y bachillerato), 51.722 de fórmulas manuscritas de AI Hub, 8.010 de Google MathWriting y 8.985 adicionales. Se reservaron 28.491 líneas con sílabas no vistas en entrenamiento para evaluar generalización.

## Capacidades

- Generación de líneas manuscritas en coreano, inglés y fórmulas matemáticas a partir de una referencia de estilo.
- Transferencia de estilo caligráfico desde una sola línea de referencia.
- Soporte de un vocabulario de 11.395 glifos: sílabas hangul, letras latinas, dígitos y símbolos matemáticos.
- Condicionamiento por posición de carácter para evitar duplicaciones y omisiones.
- Generación de páginas multilínea mediante el script `page.py`, que divide por espacios.
- Aumentación de datos para entrenamiento de OCR.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni visión general (solo image-to-image de escritura).

## Casos de uso

- Aumentación de datos para OCR de escritura coreana: el modelo permite generar decenas de miles de líneas con un estilo de escritor concreto para entrenar reconocedores. Los autores reportaron 107.000 líneas en coreano, 208.000 en inglés y 14.000 de fórmulas generadas para este fin.
- Generación de corpus con terminología no presente en los datos públicos: al aceptar texto libre, se pueden sintetizar líneas con vocabulario universitario o técnico que los apuntes escolares de AI Hub no cubren.
- Creación de fuentes de escritura personalizadas: a partir de una línea de referencia se pueden generar muestras de un estilo concreto para investigación en tipografía o diseño.
- Generación de fórmulas matemáticas manuscritas: útil para entrenar reconocedores de expresiones matemáticas, aunque el autor advierte de que los superíndices con `^` aún fallan.
- Evaluación de robustez de OCR: generando pares texto-imagen controlados se pueden construir conjuntos de test con verdad conocida.
- Investigación en transferencia de estilo: el componente contrastivo de estilo y los tokens de estilo permiten estudiar cómo se desacopla la identidad caligráfica del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta métricas internas de fidelidad de generación evaluadas con KoHandOCR sobre 16 muestras por frase y dos escritores:

| Frase de entrada | Líneas que se releen igual que la entrada |
|---|---|
| Frase en coreano | 31/32 |
| `P(X\|Y) = 10/3` | 32/32 |
| Frase en inglés | 19/32 |
| Fórmula con superíndice | 15/32 |

Además, el autor indica un efecto medido sobre OCR: las palabras inglesas presentes más de 10 veces en los datos generados mejoraron la precisión de reconocimiento de 0,622 a 0,726. En cambio, en evaluación con apuntes escolares sin terminología de especialidad no se observó diferencia al añadir datos generados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos de 153 MB en fp16 y un VAE congelado, la inferencia cabe en cualquier GPU consumer con al menos 4 GB.
- GPU recomendadas: el autor reporta velocidad de 4 líneas en 2,2 s con 20 pasos en una RTX A4000 (más 4 s de carga).
- Compatible con GPU consumer (RTX 3060, RTX 4060, RTX 4090) y con CPU (`--device cpu`); también soporta MPS en Apple Silicon.
- Opciones de despliegue: scripts `pen.py` y `page.py` del propio repositorio sobre PyTorch, diffusers, transformers, safetensors, pillow y numpy. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,2 s para 4 líneas a 20 pasos en RTX A4000; con `--steps 10` el autor indica aproximadamente el doble de velocidad.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El autor no cita alternativas de síntesis de escritura coreana con las que comparar parámetros, contexto, rendimiento o licencia. Como referencia de la categoría, el modelo usa como VAE el componente `stabilityai/sd-vae-ft-mse` de Stable Diffusion, pero no se dispone de datos comparativos frente a otros generadores de escritura manuscrita.

## Limitaciones y advertencias

- Límite de 24 caracteres por línea; los textos más largos deben dividirse con `page.py` por espacios.
- El símbolo `^` (superíndice) no se genera correctamente.
- La fidelidad no es perfecta en todas las generaciones: el autor recomienda generar varias líneas con `--n` y seleccionar, especialmente en inglés y fórmulas.
- Los caracteres fuera del vocabulario de 11.395 glifos se omiten con un aviso.
- Referencias de escritura muy finas, tenues o de color reducen el parecido del estilo generado.
- Las salidas son imágenes en blanco negro limpias, sin textura de papel.
- La licencia Apache-2.0 permite uso comercial, pero el autor prohíbe explícitamente el uso para suplantar la letra de una persona con fines de fraude, falsificación de firmas o documentos.
- Riesgo de sesgo derivado del corpus: los datos de entrenamiento son mayoritariamente apuntes escolares coreanos, lo que puede limitar la variedad de estilos y de vocabulario.
- El modelo no es un OCR ni un modelo de lenguaje: no procesa ni genera texto en formato digital, solo imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/gaebalja626/Kor_HandWriting_Generator
- AI Hub (fuente de datos de entrenamiento): https://aihub.or.kr
