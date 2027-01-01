# HailLRBSama/koma

## Resumen

Koma es un clasificador de vídeo muy pequeño (decenas de miles de parámetros) desarrollado por Rushil (usuario HailLRBSama) que determina, para cada par de fotogramas consecutivos de un clip de animación, si se ha producido un dibujo nuevo o si el dibujo se mantiene. A partir de esas decisiones reconstruye el *timing* de la animación: si va a unos, dos o tres, o si hay un *hold*. No analiza la imagen completa, sino un vector de 14 medidas de diferencia entre fotogramas (25.444 parámetros en la versión original; 34.085 en la variante para fuego) procesado por cinco redes convolucionales 1D.

El problema que resuelve es difícil porque la comparación directa de píxeles falla: la lluvia, el movimiento de cámara y el ruido de vídeo cambian la imagen aunque el dibujo sea el mismo. Koma elimina la lluvia y compensa el desplazamiento de cámara antes de medir, y añade reglas heurísticas para los casos límite (ruido de vídeo, cambios de pocos píxeles como bocas que hablan). Es relevante por su coste computacional mínimo (corre en un portátil sin GPU) y porque alimenta una herramienta pública de análisis de animación, Lrb-Lens.

El modelo se publica con licencia MIT, en formato safetensors y con un script de inferencia (`koma.py`) que imprime el timing estimado del clip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco redes convolucionales 1D pequeñas sobre un vector de 14 características por par de fotogramas (más 8 medidas adicionales en la variante fire) |
| Parametros totales | 25.445 (versión original); 34.085 (versión fire) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación por pares de fotogramas, no modelo autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar; el tamaño es tan reducido que la cuantización no es relevante) |
| Idiomas soportados | no disponible (no procesa texto; el modelo es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` y `model_fire.safetensors`) |

## Arquitectura y entrenamiento

Koma no es un transformer ni un modelo multimodal: es un pipeline de visión clásica más un clasificador ligero. El preprocesado elimina la lluvia y deshace el movimiento de cámara entre dos fotogramas; a continuación se extraen 14 números que describen cuánto sigue siendo distinto (por ejemplo, la mayor área contigua que ha cambiado). Cinco redes convolucionales 1D leen esos 14 valores para el par de fotogramas y para los cuatro pares a cada lado de él; sus respuestas se promedian. Después se aplican dos reglas: si nada supera el nivel de ruido de vídeo, el dibujo se considera *held*; si el 98 % de la imagen está perfectamente quieto y solo cambia un punto diminuto, se cuenta como dibujo nuevo (pensado para bocas que hablan lejos de la cámara). La variante fire añade 8 medidas sobre contornos oscuros y zonas no coloreadas como fuego, porque las llamas cambian cada fotograma aunque el dibujo esté retenido.

Entrenamiento del original: 1.179 pares de fotogramas de 7 clips, etiquetados a mano como "new" o "held" por una sola persona; AdamW, 60 épocas, dropout y algo de ruido añadido, con ponderación uniforme por clip. La variante fire se entrenó con 2.840 pares etiquetados de 21 clips. Los clips no se distribuyen por derechos de autor; las etiquetas están en el repositorio de GitHub del proyecto. Los datos de fotogramas proceden de anime a ~24 fps.

## Capacidades

- Clasificación binaria por par de fotogramas: "dibujo nuevo" frente a "dibujo retenido".
- Estimación del *timing* del clip (unos, dos, tres, *holds*) y recuento de dibujos por clip.
- Robustez ante lluvia, ruido de vídeo y movimiento de cámara mediante preprocesado específico.
- Variante `--fire` para clips con fuego, humo u oscuridad, basada en separación por contornos.
- No procesa texto, audio ni reconocimiento de personajes u objetos.
- No requiere GPU: inferencia en CPU sobre vídeo leído con OpenCV.
- No proporciona detección de cortes de plano ni conversión de tasas de fotogramas en `koma.py` (el proyecto completo sí lo hace).

## Casos de uso

- Análisis de *timing* en estudios de animación: evaluar si una secuencia de acción está animada a unos, dos o tres, y detectar *holds* largos, para revisar el ritmo antes de la fase de limpieza.
- Herramientas de crítica y análisis (como Lrb-Lens): explicar por qué una escena de lucha se percibe como rápida contando dibujos reales por segundo.
- Restauración y control de calidad de archivos: detectar clips remuestreados o interpolados artificialmente al identificar si los dibujos son únicos o duplicados.
- Docencia e investigación sobre animación japonesa: cuantificar el uso de *limited animation* en distintas series o épocas con un clasificador de coste mínimo.
- Generación de metadatos de vídeo en pipelines de indexado: almacenar el patrón de *timing* por escena en una base de datos.
- Preprocesado para modelos generativos de vídeo: etiquetar pares de fotogramas duplicados para evitar ruido en el entrenamiento de interpoladores u otros modelos.
- Análisis de escenas con fuego o humo mediante la variante `--fire`, segmentando sobre contornos en lugar de color.

## Benchmarks y rendimiento

| Test | Pares | Baseline de reglas | Koma (original) | Koma fire |
|---|---|---|---|---|
| Clips de entrenamiento (validación cruzada por clip) | 1.179 | 90,1 % | 94,7 % | no probado |
| Nuevas escenas de una serie vista en entrenamiento | 223 | 94,6 % | 91,9 % | no probado |
| Serie nunca vista, clip de lucha | 162 | 90,7 % | 93,2 % | no probado |
| 4 clips nuevos con fuego, humo, oscuridad y calma | 404 | no reportado | 73,8 % | 87,1 % |
| 3 clips de test antiguos | 385 | no reportado | 94,8 % | 92,7 % |

Notas de los resultados: las métricas son precisión a nivel de par de fotogramas. El paso heurístico 5 (cambio puntual) cuesta 4 pares de 789 en los 7 clips de test (3 en la versión fire) y ayuda a subir a 160/161 pares en una escena de conversación. Tras el test de nuevas escenas se añadió el paso 4, que sube la cifra a 96,0 % en ese conjunto, pero se reporta 91,9 % porque el ajuste se hizo tras observar los errores. Con fuego intenso solo acierta 65 de 104 pares. El clip de "serie nunca vista" fue etiquetado por un LLM (Claude) con los fotogramas desordenados y antes de ejecutar Koma; la ventaja es de solo 4 pares. Pista base de "responder siempre la clase más común": ~61 %.

## Requisitos de hardware

- VRAM: no disponible como requisito de GPU; 25.444 parámetros en fp32 ocupan unos 100 KB. Es un modelo de CPU por diseño.
- CPU: cualquier máquina con Python 3, `torch`, `numpy`, `opencv-python` y `safetensors`; corre en un portátil sin tarjeta gráfica.
- GPU: no necesaria. Funciona igualmente sobre A100, H100, RTX 4090 o similares si se desea, pero no aporta.
- Despliegue: script `koma.py` incluido en el repositorio de Hugging Face (descargar `koma.py`, `model.safetensors` y `model_fire.safetensors` en la misma carpeta). No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles como cifras publicadas; el cuello de botella será la decodificación y el preprocesado de vídeo con OpenCV, no la red.
- Repo de pesos: 0,0 GB según Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koma (original) | 5 CNN 1D sobre 14 medidas | 25.445 | Pares de fotogramas a ~24 fps | MIT | Hugging Face + GitHub |
| Koma fire | 5 CNN 1D sobre 22 medidas | 34.085 | Igual, optimizado para fuego/humo | MIT | Hugging Face + GitHub |
| Baseline de reglas (proyecto Lrb-Lens) | Heurística | 0 | Igual | MIT (repo) | GitHub |
| Modelos genéricos de clasificación de vídeo (p. ej. VideoMAE, TimeSformer) | Transformer de vídeo | Decenas de millones | Clips cortos, sin timing por fotograma | Variable | Hugging Face / papers |

No se han publicado comparativas formales frente a modelos de clasificación de vídeo estándar; la única línea base reportada es el sistema de reglas manuales del propio autor, con precisión 90,1 % (validación cruzada) y 94,6 % (nuevas escenas), frente a 94,7 % y 91,9 % de Koma. Los modelos genéricos de clasificación de vídeo no están diseñados para esta tarea de detección de dibujo nuevo por fotograma, por lo que no son comparables directamente.

## Limitaciones y advertencias

- Fuego y humo: en la serie no vista, 10 de los 11 errores del original provienen de efectos que se mueven detrás de un personaje quieto y se cuentan como dibujos nuevos. La variante fire mejora en esos clips (87,1 %) pero empeora en clips sin efectos (92,7 % frente a 94,8 %).
- Falla en luchas oscuras y rápidas y en movimientos de cámara veloces, donde se le escapan dibujos nuevos.
- Entrenado y evaluado con muy pocos clips (7 para el original, 21 para fire), por lo que cabe esperar sorpresas con estilos de animación muy diferentes.
- Los conjuntos de test se han reutilizado durante el desarrollo, así que una evaluación limpia puede dar cifras más bajas.
- Un *hold* no implica que no se mueva nada: un desplazamiento rápido de cámara sobre un único dibujo también se clasifica como hold.
- Asume ~24 fps; `koma.py` no convierte otras tasas ni detecta cortes de plano, por lo que los resultados pueden diferir ligeramente de la aplicación completa.
- No reconoce personajes, objetos ni texto.
- El paso heurístico 5 puede confundir un destello de luz con un dibujo nuevo.
- Dependencia de etiquetado manual de una sola persona y, en un clip de test, de etiquetas generadas por un LLM.
- Licencia MIT: permite uso comercial y modificación, con atribución y sin garantía; los clips de entrenamiento no se distribuyen por derechos de autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HailLRBSama/koma
- Proyecto Lrb-Lens (código): https://github.com/lrb69/lrb-lens
- Etiquetas de entrenamiento: https://github.com/lrb69/lrb-lens/tree/main/data
- Demo en vivo: https://lrb-lens.vercel.app
