# kaczyniec/lytic-bubble-classification

## Resumen

Lytic bubble classification es una coleccion de clasificadores por celula entrenados para detectar *burbujeo litico piroptotico* en secuencias de microscopia de celulas vivas (time-lapse). El autor, kaczyniec, publica un conjunto de checkpoints con arquitecturas CNN y ViT, organizados en pares profesor/alumno mediante destilacion de conocimiento (knowledge distillation). El objetivo practico es disponer de modelos "alumno" que solo necesiten campo claro (brightfield) y, opcionalmente, una tincion nuclear, de modo que puedan puntuar experimentos en los que no se adquirieron los marcadores fluorescentes de muerte celular que si usan los profesores.

El paquete incluye dos profesores de cinco canales (`dna`, `pi`, `dpc`, `ce`, `bf`) y tres alumnos destilados de dos y un canal. Los alumnos ViT en brightfield alcanzan 0.955 de PR-AUC en test, frente a 0.881 de la CNN alumno en el mismo canal, lo que convierte al ViT en el modelo sin marcadores mas solido de la coleccion.

Se trata de un modelo de investigacion (0.7 GB de repositorio, sin licencia declarada, sin descargas ni likes en el momento de la consulta) orientado a cuantificar piroptosis en time-lapses de celulas vivas; el autor indica explicitamente que no es una herramienta diagnostica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D (`CellClassification2`) y ViT hibrido con `Conv3d` + `vit_base_patch16_224` (`ViTStudentConv3D`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada fija `(B, C, 3, 64, 64)`: 3 instantes, crop 64x64, salida logit unico) |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (state_dict de PyTorch) con sidecar `.json` por alumno |

Composicion de los checkpoints:

| Archivo | Rol | Canales de entrada | `in_channels` | PR-AUC val | PR-AUC test |
|---|---|---|---|---|---|
| `cnn/CellClassification2_frac_1.0_seed_2027_es.pth` | CNN profesor | 5 | 5 | 0.9904 | 0.9954 |
| `cnn/CellClassification2_BF_Only_frac1_a0.75_N100000_seed2027.pth` | CNN alumno | `bf` | 1 | 0.8471 | 0.8806 |
| `cnn/CellClassification2_BF_Plus_Nuc_frac1_a0.75_N100000_seed2027.pth` | CNN alumno | `dna`, `bf` | 2 | 0.9168 | 0.9177 |
| `vit/ViT_Conv3D_frac_1.0_seed_2031_es.pth` | ViT profesor | 5 | 5 | 0.9827 | 0.9877 |
| `vit/ViT_Conv3D_BF_Only_frac1_a0.75_N100000_seed2031.pth` | ViT alumno | `bf` | 1 | 0.9560 | 0.9548 |

## Arquitectura y entrenamiento

`CellClassification2` es una CNN tridimensional que abre con `InstanceNorm3d` y procesa directamente el tensor de tres instantes temporales y cinco canales. `ViTStudentConv3D` es una variante hibrida: una `Conv3d(in_channels, 3, kernel_size=(3,3,3))` colapsa el eje temporal a tres planos, que se reescalan por interpolacion bilineal de 64 a 224 pixeles y se introducen en un `vit_base_patch16_224` de `timm` con una cabeza de un logit. Ambas arquitecturas normalizan internamente por crop (la CNN con instancia normalizada y el ViT con un z-score recortado por canal), por lo que no hace falta estandarizacion externa y una ganancia constante por fotograma se cancela.

Los alumnos se obtuvieron por destilacion offline sobre un profesor congelado con una perdida mixta `L = alpha * L(etiquetas manuales) + (1 - alpha) * L(etiquetas del profesor)`. Los tres alumnos publicados usan `alpha = 0.75`, fraccion manual completa (`frac = 1.0`) y 100.000 ejemplos automaticos etiquetados por el profesor. `alpha = 0.75` se selecciono sobre una rejilla `(alpha, N)` promediada en cinco semillas; los checkpoints liberados corresponden a una sola semilla de la celda ganadora, no a la media. Los profesores se entrenaron con parada temprana segun PR-AUC de validacion. Los tres archivos CNN son de semilla 2027 y los dos ViT de semilla 2031: el profesor ViT de semilla 2027 en esa fraccion manual no se conservo, pero la receta es identica y el alumno de semilla 2031 cae dentro de la dispersion de cinco semillas (0.9590 ± 0.0019 en validacion).

El orden de canales del crop de cinco canales es `['dna', 'pi', 'dpc', 'ce', 'bf']`, de modo que `bf` es el indice 4 y `dna` el indice 0. El campo `channel_indices` del sidecar indexa sobre ese orden. La salida es un logit al que hay que aplicar una sigmoide para obtener P(piroptotico). Los sidecars no registran `img_size`, que es 224 en todos los checkpoints del repositorio. Las definiciones de los modulos no se incluyen en el repositorio.

## Capacidades

- Clasificacion binaria por celula de burbujeo litico piroptotico a partir de tres fotogramas consecutivos de un crop 64x64.
- Inferencia *label-free* con solo brightfield (alumnos de 1 canal) o brightfield mas tincion nuclear `dna` (alumno CNN de 2 canales).
- Puntuacion de series temporales de microscopia de celulas vivas: permite seguir tendencias dentro de una pelicula y comparar rangos entre condiciones.
- Profesores de cinco canales (`dna`, `pi`, `dpc`, `ce`, `bf`) para escenarios con marcadores fluorescentes disponibles.
- Robustez a ganancia global por fotograma gracias a la normalizacion interna por crop.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Analisis retrospectivo de experimentos sin marcadores de muerte: aplicar el alumno ViT en brightfield (0.955 PR-AUC en test) a time-lapses ya adquiridos en los que no se grabo PI ni tinciones de muerte, recuperando una senal de piroptosis que antes no era medible.
- Cribado de alto contenido en placas de 96 o 384 pocillos: el alumno de un canal reduce el tiempo de adquisicion y la exposicion luminica, algo critico en imagen de celulas vivas durante horas o dias.
- Seguimiento de cinetica de muerte por celula: al puntuar cada crop por fotograma se obtiene una curva temporal de P(piroptotico) por celula, util para estimar el instante de inicio del burbujeo.
- Control de calidad de experimentos de piroptosis: comparar el alumno en brightfield con el profesor de cinco canales sobre el mismo subconjunto de peliculas para detectar desviaciones de calibracion o de dominio antes de analizar el lote completo.
- Anotacion asistida y mineria de ejemplos: usar los profesores CNN o ViT (0.9954 y 0.9877 PR-AUC en test) para preetiquetar crops y priorizar la revision manual, reduciendo el coste de anotacion.
- Investigacion en destilacion de conocimiento multimodal a un canal: la coleccion incluye pares profesor/alumno emparejados por semilla, lo que sirve como referencia reproducible para estudiar la perdida de rendimiento al pasar de cinco canales a uno.
- Experimentos de bajo presupuesto con microscopia de campo claro: laboratorios sin filtros de fluorescencia pueden obtener una medida ordinal de piroptosis usando el alumno ViT y comparar rangos y tendencias, no probabilidades absolutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es PR-AUC sobre particiones de validacion y test etiquetadas manualmente, recogidas en la tabla de especificaciones (profesor CNN 0.9904/0.9954; alumno CNN BF 0.8471/0.8806; alumno CNN BF+Nucleo 0.9168/0.9177; profesor ViT 0.9827/0.9877; alumno ViT BF 0.9560/0.9548). Para el alumno ViT se menciona ademas una media de 0.9590 ± 0.0019 en validacion sobre cinco semillas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por arquitectura, el ViT emplea `vit_base_patch16_224` (~86 M de parametros de backbone) alimentado con tres planos de 224x224, por lo que la inferencia por lotes pequenos cabe en GPU consumer; los profesores de cinco canales requieren mas memoria al procesar cinco canales frente a uno.
- GPU recomendadas: no disponible en la documentacion. Cualquier GPU con PyTorch CUDA es suficiente para el backbone ViT base; para procesar peliculas completas conviene reutilizar lotes y ejecutar en GPU de gama media o alta.
- GPU consumer: por el tamano del backbone ViT base y de la CNN, el modelo cabe en tarjetas consumer con 8-16 GB de VRAM siempre que se controle el tamano de batch; no hay cifras publicadas de ocupacion de memoria.
- Despliegue: el repositorio solo distribuye `state_dict` y no incluye las definiciones de los modulos, por lo que es necesario reconstruir `CellClassification2` y `ViTStudentConv3D` antes de cargar los pesos. No hay pesos GGUF ni integracion directa con vLLM, Ollama o TGI; el despliegue natural es un script de PyTorch con `torch.load(..., weights_only=True)` y `model.eval()`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto temporal | Rendimiento (test PR-AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kaczyniec/lytic-bubble-classification (ViT alumno BF) | no disponible (~86 M de backbone) | 1 canal, 3x64x64 | 3 fotogramas | 0.9548 | no disponible | Hugging Face, `.pth` |
| kaczyniec/lytic-bubble-classification (CNN alumno BF) | no disponible | 1 canal, 3x64x64 | 3 fotogramas | 0.8806 | no disponible | Hugging Face, `.pth` |
| Modelos comparables de deteccion de muerte celular | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada modelos externos comparables con cifras para contrastar; la comparativa se limita a los checkpoints del propio repositorio.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: time-lapses de campo amplio en un Operetta, una unica linea celular y un unico aumento. El rendimiento en otros instrumentos, tipos celulares o aumentos no esta caracterizado y se ha observado degradacion.
- Sensibilidad a la escala: los modelos aprendieron un tamano aparente de nucleo fijo (~88 px² de area de contorno en entrenamiento). Los crops de peliculas de mayor aumento deben reescalarse hacia abajo antes de puntuar o las predicciones se derrumban.
- Sensibilidad a la textura: el modelo depende del detalle de alta frecuencia; fuera de dominio es necesario ajustar la autocorrelacion lag-1 del pixel de brightfield (~0.80) mediante un desenfoque gaussiano suave.
- Calibracion entre modelos: las probabilidades de distintos checkpoints no estan en una escala comun fuera de dominio; deben compararse rangos y tendencias dentro de una misma pelicula, no probabilidades absolutas entre modelos.
- Especificidad de modo de muerte: los modelos separan piroptosis de celulas sanas, pero los alumnos de brightfield no han sido validados como especificos frente a apoptosis o necroptosis y no debe asumirse que lo sean.
- Riesgo de lectura silenciosa erronea: alimentar canales que no coinciden con los esperados por el sidecar produce resultados basura sin aviso; hay que leer siempre `channel_indices` y `in_channels`.
- Licencia no declarada: al no figurar licencia en la model card, el uso comercial queda sin autorizacion explicita y requiere contactar con el autor.
- No es una herramienta diagnostica: el autor la define como coleccion de modelos de investigacion para puntuar piroptosis en time-lapses.
- Los checkpoints publicados son una semilla individual de la celda ganadora de la rejilla, por lo que sus puntuaciones pueden diferir de las medias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaczyniec/lytic-bubble-classification
- Repositorio de checkpoints (mismo enlace, seccion de archivos): https://huggingface.co/kaczyniec/lytic-bubble-classification/tree/main
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
