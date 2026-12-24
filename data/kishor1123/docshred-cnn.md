# kishor1123/docshred-cnn

## Resumen

DocShred CNN baselines es un conjunto de modelos de vision por computador desarrollados por kishor1123 para reconstruir documentos triturados. A partir de los fragmentos de una pagina, cada modelo genera vectores unitarios por lado del fragmento, de modo que la probabilidad de que el fragmento *j* sea vecino derecho (o inferior) del fragmento *i* se calcula mediante un producto escalar entre vectores, permitiendo puntuar una pagina completa con una unica multiplicacion de matrices. Se ofrecen dos arquitecturas base (ResNet-50 y EfficientNetV2-S) y tres variantes por tipo de trituradora: corte en tiras (strip-cut), corte cruzado (cross-cut) y micro-corte (micro-cut).

El modelo se entrena sobre el dataset DocShred, compuesto por paginas de DocLayNet (documentos financieros, cientificos, legales, tecnicos, patentes y manuales) trituradas de forma simulada. La relevancia actual radica en su utilidad como linea base reproducible para tareas de reconstruccion de documentos (jigsaw puzzle) y en su integracion directa con la libreria `timm` y el formato `safetensors`. El autor indica explicitamente que estos modelos son bastante mas debiles que sus variantes `docshred-dinov3` y `docshred-convnextv2`, y que se incluyen principalmente como termino de comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 y EfficientNetV2-S) con cabeza de attention-pooling por lado del fragmento |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada modelo parte de pesos preentrenados de `timm` (`timm/resnet50.a1_in1k` y `timm/tf_efficientnetv2_s.in21k_ft_in1k`) y anade una pequena cabeza de attention-pooling que produce un embedding por cada lado del fragmento. La puntuacion entre fragmentos se obtiene como producto escalar entre los vectores del lado derecho de un fragmento y el lado izquierdo del candidato, o entre el lado inferior y el lado superior, respectivamente. El entrenamiento es contrastivo con perdida InfoNCE, optimizador AdamW y schedule coseno: los vecinos verdaderos de un fragmento se contrastan frente a todos los demas fragmentos del batch, la mayoria pertenecientes a la misma pagina. Las primeras ejecuciones se realizaron durante 20.000 pasos sobre una mezcla equilibrada de fragmentos planos y curvados. Los hiperparametros concretos de cada variante se almacenan en el `config.json` de cada carpeta.

## Capacidades

- Prediccion de adyacencia entre fragmentos de una pagina triturada (vecino derecho e inferior).
- Generacion de embeddings por lado de fragmento para construir matrices de puntuacion completas.
- Soporte de tres tipos de trituradora: strip-cut, cross-cut y micro-cut.
- Manejo de fragmentos planos y curvados (curled).
- Integracion con `timm`, `safetensors`, `huggingface_hub` y el paquete `shredbench` del repositorio.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Reconstruccion forense de documentos triturados en entornos simulados: el modelo permite puntuar todas las parejas de fragmentos de una pagina con un producto de matrices y resolver el orden mediante un solver (el ejemplo oficial usa `elkai`).
- Linea base academica en investigacion de jigsaw puzzle solving: sirve para comparar metodos CNN clasicos frente a enfoques basados en transformers de vision como DINOv3 o ConvNeXtV2.
- Generacion de embeddings para pipelines de recuperacion y revision: el formato safetensors y la carga via `timm` facilitan integrarlo en scripts existentes.
- Evaluacion reproducible de tecnicas de reconstruccion: el repositorio `shredbench` incluye scripts para repetir el test sobre una copia local del dataset con `python -m shredbench.evaluate --run cross/effnetv2_s --config cross --shape curled`.
- Prototipado de demos de reconstruccion de documentos con 150 dpi y fragmentos alineados verticalmente.
- Investigacion sobre robustez a curvatura de fragmentos: el autor reporta metricas separadas para estado plano y curvado, util para estudiar degradacion.
- Deteccion de campos tabulares en documentos tecnicos: en cross-cut y micro-cut la metrica "below" alcanza valores altos (hasta 93,3% con EfficientNetV2-S en micro-cut plano), util en documentos con estructura vertical.

## Benchmarks y rendimiento

Los resultados publicados corresponden al split de test (4.999 paginas), expresados en porcentaje. "Right" y "below" indican la proporcion de fragmentos cuyo vecino verdadero en ese lado obtiene la puntuacion mas alta entre todos los fragmentos de la pagina. "Perfect pages" indica la proporcion de paginas cuyas tiras se reordenaron correctamente en su totalidad.

### Strip-cut (tiras de 6 mm, aprox. 37 fragmentos por pagina)

| Modelo | Flat: right | Flat: perfect pages | Curled: right | Curled: perfect pages |
|---|---|---|---|---|
| ResNet-50 | 35,3 | 0,0 | 25,2 | 0,1 |
| EfficientNetV2-S | 47,7 | 0,0 | 31,7 | 0,9 |

### Cross-cut (4 x 40 mm, aprox. 450 fragmentos por pagina)

| Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|
| ResNet-50 | 8,3 | 72,2 | 12,3 | 50,6 |
| EfficientNetV2-S | 13,1 | 87,9 | 40,9 | 61,7 |

### Micro-cut (2 x 15 mm, aprox. 2.200 fragmentos por pagina)

| Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|
| ResNet-50 | 7,5 | 83,8 | 1,0 | 37,3 |
| EfficientNetV2-S | 46,4 | 93,3 | 7,4 | 57,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de CNN del orden de decenas de millones de parametros (ResNet-50 y EfficientNetV2-S) el requisito es moderado y cabe en GPUs consumer.
- GPU recomendadas: no disponible en la documentacion del autor; el repositorio usa `torch.device("cuda" if torch.cuda.is_available() else "cpu")`, por lo que funciona tanto en GPU como en CPU.
- Cabe en GPU consumer: si, cualquier GPU con al menos unos pocos GB de VRAM; la inferencia puede ejecutarse en CPU sin modificaciones.
- Opciones de despliegue: `timm` + `safetensors` (viaje oficial), con `torch` en GPU o CPU; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision CNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El propio autor referencia dos modelos comparables dentro de su familia:

| Modelo | Tipo | Strip-cut flat right | Cross-cut flat below | Mic-cut flat below | Licencia |
|---|---|---|---|---|---|
| docshred-cnn (effnetv2_s) | CNN | 47,7 | 87,9 | 93,3 | Apache-2.0 |
| docshred-dinov3 | ViT/self-supervised | no disponible en esta ficha | no disponible | no disponible | no disponible |
| docshred-convnextv2 | CNN moderno | no disponible en esta ficha | no disponible | no disponible | no disponible |

El autor senala que tanto `docshred-dinov3` como `docshred-convnextv2` son bastante mas fuertes que las lineas base CNN aqui presentadas; sin embargo, no se incluyen sus cifras numericas en la informacion disponible para esta ficha.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente sobre triturado simulado; no hay pruebas sobre papel triturado real.
- Los fragmentos deben estar en orientacion vertical, con la cara impresa hacia arriba, a 150 dpi y pertenecer a una unica pagina.
- El corpus proviene de DocLayNet (financiero, cientifico, legal, tecnico, patentes y manuales); no se representan escritura manual, recibos ni cartas.
- Los fragmentos curvados siguen siendo dificiles: los porcentajes de "right" caen sustancialmente respecto a los planos.
- La tasa de paginas perfectas es 0,0 en strip-cut plano para ambos modelos y muy baja en general, por lo que no sirve como solucion autonoma de reconstruccion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero el modelo puede sugerir adyacencias incorrectas con puntuaciones altas cuando la pagina es compleja o contiene fragmentos repetitivos.
- Licencia Apache-2.0, compatible con uso comercial y modificaciones; no se indica ninguna restriccion adicional.
- Los enlaces a dataset y repositorio no tienen garantia de mantenimiento; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-cnn
- Repositorio de codigo, resultados y white paper: https://github.com/kishordgupta/docshred
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Modelo comparable docshred-dinov3: https://huggingface.co/kishor1123/docshred-dinov3
- Modelo comparable docshred-convnextv2: https://huggingface.co/kishor1123/docshred-convnextv2
