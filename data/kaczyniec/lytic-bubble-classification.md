# kaczyniec/lytic-bubble-classification

## Resumen

`kaczyniec/lytic-bubble-classification` es una coleccion de clasificadores por celula que detectan "lytic bubbling" piroptotico a partir de recortes cortos de time-lapse de microscopia de celulas vivas. El interes del repositorio reside en los modelos *student*: leen unicamente brightfield (u opcionalmente brightfield mas tincion nuclear), por lo que pueden puntuar experimentos en los que no se adquirieron los marcadores fluorescentes de muerte celular que necesitan los modelos *teacher*.

La coleccion incluye tres checkpoints CNN (un teacher de 5 canales y dos students destilados de 1 y 2 canales) y un teacher ViT con colapsador Conv3D. Todos operan sobre tensores de forma `(B, C, 3, 64, 64)`: tres puntos temporales consecutivos de un recorte de 64x64 centrado en una celula, y devuelven un unico logit al que se aplica sigmoide para obtener P(piroptotico).

Es relevante porque demuestra que es posible destilar la senal de cinco canales fluorescentes a un unico canal brightfield con una perdida de PR-AUC moderada (de 0,9954 a 0,8806 en test), habilitando analisis label-free en experimentos retrospectivos o de alto rendimiento donde la tincion fluorescente no estaba disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (`CellClassification2`) y ViT (`ViTStudentConv3D`: Conv3d + `vit_base_patch16_224` de timm) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada `(B, C, 3, 64, 64)` = 3 timepoints de un crop 64x64 |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (state_dict de PyTorch) con sidecar `.json` para students |
| Canales de entrada | 5 (`dna`, `pi`, `dpc`, `ce`, `bf`) en teachers; 1 (`bf`) o 2 (`dna`, `bf`) en students |
| Salida | 1 logit (sigmoide = P(piroptotico)) |
| Normalizacion | interna por crop (`InstanceNorm3d` en CNN; z-score recortado por canal en ViT) |

## Arquitectura y entrenamiento

La rama CNN usa `CellClassification2`, que abre con `InstanceNorm3d` y procesa el tensor `(B, C, 3, 64, 64)` de forma directa. La rama ViT, `ViTStudentConv3D`, colapsa el eje temporal con un `Conv3d(in_channels, 3, kernel_size=(3, 3, 3))`, reescala bilinealmente de 64 a 224 y alimenta un backbone `vit_base_patch16_224` de `timm` con cabeza de un logit. Ambas normalizan internamente, de modo que no se requiere estandarizacion externa y una ganancia constante por frame se cancela.

Los students se obtuvieron por destilacion offline sobre un teacher congelado, con una perdida mixta `L = alpha * L(etiquetas manuales) + (1 - alpha) * L(etiquetas del teacher)`. Los dos students publicados usan `alpha = 0.75`, fraccion manual completa (`frac = 1.0`) y 100 000 recortes etiquetados automaticamente por el teacher. El valor `alpha = 0.75` se selecciono sobre PR-AUC de validacion en una rejilla `(alpha, N)` promediada sobre cinco semillas; los checkpoints liberados son una sola semilla de la celda ganadora, por lo que sus puntuaciones individuales difieren de las medias de la rejilla. Los teachers se entrenaron con early stopping sobre PR-AUC de validacion.

Los tres ficheros CNN son un conjunto emparejado de la semilla 2027 (los students se destilaron exactamente del teacher incluido). El teacher ViT es de la semilla 2031: misma receta y calidad comparable, pero no se conservo el teacher ViT de la semilla 2027 en esta fraccion manual.

## Capacidades

- Clasificacion binaria por celula de piroptosis (lytic bubbling) en time-lapses de microscopia de celulas vivas.
- Operacion label-free: los students de brightfield permiten puntuar experimentos sin marcadores fluorescentes de muerte.
- Version con tincion nuclear (`dna` + `bf`) para mejorar la precision cuando hay canal nuclear disponible.
- Entrada temporal corta: tres timepoints consecutivos por crop, sin necesidad de secuencias largas.
- Invarianza a ganancia constante por frame gracias a la normalizacion interna por crop.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Analisis retrospectivo de experimentos label-free: aplicar el student `BF_Only` a time-lapses de brightfield ya adquiridos sin canal fluorescente de muerte, obteniendo un ranking de celulas candidatas a piroptosis para revision manual.
- Cribado de alto rendimiento de compuestos: puntuar placas de microscopia de brightfield con el student de 1 canal para priorizar pocillos con alta tasa de bubbling antes de confirmar con ensayos fluorescentes.
- Control de calidad en tiempo real durante adquisicion: el coste de inferencia de un student de 1 canal y crop 64x64 permite ejecutar la clasificacion sobre cada frame nuevo y marcar eventos de muerte mientras el experimento sigue en curso.
- Cuantificacion de cinetica de muerte celular: agregar los logits por celula a lo largo del time-lapse para estimar el instante de inicio del bubbling y comparar curvas entre condiciones experimentales.
- Triaje con dos niveles de confianza: usar el student `BF_Plus_Nuc` cuando exista canal `dna` para un primer filtrado de alta precision (PR-AUC test 0,9177) y reservar el teacher de 5 canales para las celulas ambiguas.
- Generacion de etiquetas pseudo-anotadas a escala: emplear el student sobre videos largos para producir etiquetas automaticas que alimenten un modelo posterior o un analisis estadistico, dado el coste reducido frente a la anotacion manual.
- Comparacion de tendencias dentro de una misma pelicula: al no estar calibradas entre checkpoints en datos fuera de dominio, usar los logits para comparar rangos y tendencias intra-pelicula (por ejemplo, entre condiciones de un mismo experimento).

## Benchmarks y rendimiento

PR-AUC sobre splits de validacion y test etiquetados manualmente (los unicos con verdad de referencia humana):

| Checkpoint | Rol | Canales | in_channels | Val PR-AUC | Test PR-AUC |
|---|---|---|---|---|---|
| `cnn/CellClassification2_frac_1.0_seed_2027_es.pth` | CNN teacher | todos (5) | 5 | 0,9904 | 0,9954 |
| `cnn/CellClassification2_BF_Plus_Nuc_frac1_a0.75_N100000_seed2027.pth` | CNN student | `dna`, `bf` | 2 | 0,9168 | 0,9177 |
| `cnn/CellClassification2_BF_Only_frac1_a0.75_N100000_seed2027.pth` | CNN student | `bf` | 1 | 0,8471 | 0,8806 |
| `vit/ViT_Conv3D_frac_1.0_seed_2031_es.pth` | ViT teacher | todos (5) | 5 | 0,9827 | 0,9877 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0,3 GB en total, por lo que cada checkpoint individual es pequeno y cabe holgadamente en cualquier GPU consumer; el ViT usa un backbone `vit_base_patch16_224` con entrada 224x224, mas costoso que las CNN pero igualmente ligero.
- GPU recomendadas: no se especifican. Por tamano de pesos, cualquier GPU con unos pocos GB de VRAM es suficiente; para procesar muchos crops en paralelo conviene una GPU con mayor ancho de banda (A100, H100, RTX 4090) para aumentar el throughput por lotes.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior), dado el tamano del repositorio y la entrada 64x64 (o 224x224 en el ViT).
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True` y `load_state_dict`), tal como muestra la model card. No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia interna del propio repositorio, la comparativa relevante es entre teacher y students:

| Modelo | Canales | Val PR-AUC | Test PR-AUC | Uso |
|---|---|---|---|---|
| CNN teacher (seed 2027) | 5 | 0,9904 | 0,9954 | Requiere marcadores fluorescentes |
| CNN student BF+Nuc (seed 2027) | 2 | 0,9168 | 0,9177 | Brightfield + tincion nuclear |
| CNN student BF-only (seed 2027) | 1 | 0,8471 | 0,8806 | Solo brightfield, label-free |
| ViT teacher (seed 2031) | 5 | 0,9827 | 0,9877 | Requiere marcadores fluorescentes |

## Limitaciones y advertencias

- Modelos de investigacion: no son herramientas diagnosticas y no deben usarse en contexto clinico.
- Dominio de entrenamiento restringido: time-lapses widefield Operetta, una sola linea celular y un solo aumento. El rendimiento en otros instrumentos, tipos celulares o aumentos no esta caracterizado y se ha observado que degrada.
- Sensibilidad a la escala: los modelos aprendieron un tamano aparente de nucleo fijo (area de contorno ~88 px² en entrenamiento). Los crops de peliculas con mayor aumento deben reescalarse antes de puntuar o las predicciones colapsan.
- Sensibilidad a la textura: son sensibles al detalle de alta frecuencia; fuera de dominio es necesario igualar la autocorrelacion de pixel lag-1 del brightfield de entrenamiento (~0,80) mediante un desenfoque gaussiano suave.
- Calibracion entre checkpoints: las probabilidades de distintos checkpoints de la coleccion no estan en una escala comun en datos fuera de dominio. Comparar rangos y tendencias dentro de una misma pelicula, no probabilidades absolutas entre modelos.
- Otras modalidades de muerte: estan entrenados para separar piroptosis de celulas sanas. Los students de brightfield no han sido validados como especificos frente a apoptosis o necroptosis y no debe asumirse que lo sean.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos cuando las condiciones de imagen se alejan del dominio de entrenamiento.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Carga de pesos: cada `.pth` es un `state_dict` desnudo y las definiciones de modulo no estan incluidas en el repositorio; es necesario reconstruir `CellClassification2` y `ViTStudentConv3D` por cuenta propia.
- Sidecar obligatorio: los students incluyen un `.json` con los `channel_indices` esperados; alimentar canales incorrectos produce resultados basura de forma silenciosa.
- No hay ViT student sobre brightfield en esta release.

## Enlaces

- Hugging Face: https://huggingface.co/kaczyniec/lytic-bubble-classification
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
