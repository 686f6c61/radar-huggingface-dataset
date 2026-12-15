# genome-spy/BPNet-WebGPU

## Resumen

BPNet-WebGPU es un paquete de pesos derivados de BPNet, una red neuronal convolucional disenada para predecir la union de proteinas al ADN (perfil de ChIP-seq) a partir de la secuencia genomica. Lo publica genome-spy y contiene 11.695 archivos de pesos que cubren 2.339 experimentos de ENCODE, con cinco pliegues (folds) por experimento. Los modelos originales proceden del Kundaje Lab.

El paquete no es un modelo de lenguaje ni un transformer generativo: es un conjunto de inferidores especializados en genomica que reciben una secuencia de ADN de 2.114 bases codificada en cuatro canales float32 (A, C, G, T) y producen un perfil de 1.000 posiciones en hebra positiva y negativa, ademas de un conteo total predicho en escala logaritmica natural. La particularidad relevante es el formato: los archivos `.bin` estan preparados para el runner WebGPU `bpnet-wgsl@1` de GenomeSpy, lo que permite ejecutar la inferencia en el navegador sobre GPU mediante WGSL.

El repositorio ocupa 5,6 GB y esta pensado para visualizacion e integracion en herramientas web de genomica, no para despliegue en servidores de LLM. Para uso con ONNX Runtime, el autor remite a la variante BPNet-ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para prediccion de perfiles de union a ADN (BPNet, segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; entrada fija de secuencia de 2.114 bases (ADN) |
| Tipos de cuantizacion | no disponible; pesos en `.bin` para el runner WebGPU `bpnet-wgsl@1` |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `.bin` (formato propio del runner WebGPU); existe variante ONNX en `genome-spy/BPNet-ONNX` |

## Arquitectura y entrenamiento

La model card describe BPNet como un modelo de prediccion de union de proteinas a ADN entrenado con datos de ENCODE por el Kundaje Lab. La entrada es una secuencia de 2.114 bases codificada en cuatro canales float32 en orden A, C, G, T (1 para la base coincidente, 0 en el resto; las bases desconocidas usan cuatro ceros). El modelo tambien acepta controles opcionales: `profile_controls` con forma `[1, 2, 1000]` (conteos de control por posicion en hebra positiva y negativa) y `count_controls` con forma `[1, 2]` (totales de control en logaritmo natural). Si no hay controles medidos, se pueden pasar ceros para prediccion solo a partir de secuencia.

Las salidas son `profile_logits` con forma `[1, 2, 1000]` y `log_counts` con forma `[1, 1]`. Las 1.000 bases predichas comienzan 557 bases dentro de la secuencia de entrada (referencia humana hg38). Los dos canales de salida corresponden a hebra positiva y negativa y comparten un unico conteo total. El runner procesa una secuencia cada vez.

No se detallan en la informacion disponible el numero de capas, filtros, tokens de entrenamiento ni si hubo tecnicas de ajuste adicionales; esa informacion figura en `original-metadata.tar.gz`, que no se ha inspeccionado.

## Capacidades

- Prediccion de perfil de union de proteinas a ADN (ChIP-seq) a lo largo de 1.000 posiciones en hebras positiva y negativa.
- Prediccion del conteo total de union en escala logaritmica natural.
- Uso de controles experimentales opcionales (perfil y conteo) para condicionar la prediccion, o modo solo secuencia con controles a cero.
- Ejecucion en navegador mediante WebGPU con el runner `bpnet-wgsl@1` de GenomeSpy.
- Cobertura de 2.339 experimentos con cinco pliegues cada uno (11.695 archivos de pesos).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Visualizacion interactiva de ChIP-seq en el navegador: cargar un experimento desde `manifest.json` y ejecutar el runner `bpnet-wgsl@1` para mostrar el perfil predicho junto a las pistas genomicas en GenomeSpy.
- Exploracion de variantes: introducir secuencias con variantes respecto a hg38 y comparar el perfil predicho con el de referencia para estimar el efecto sobre la union de la proteina.
- Prediccion solo a partir de secuencia en regiones sin datos de control: usar controles a cero cuando no se dispone de controles experimentales emparejados.
- Seleccion de experimentos relevantes: recorrer los 2.339 experimentos del manifiesto para localizar el factor o condicion de interes y descargar solo los pliegues necesarios.
- Integracion en pipelines de analisis con ONNX Runtime: emplear la variante `genome-spy/BPNet-ONNX` cuando el despliegue no es en navegador.
- Ensamblaje de consenso entre pliegues: combinar las predicciones de los cinco folds de un experimento para reducir la varianza de la prediccion.
- Docencia y demostraciones: ejecutar inferencia genomica en el cliente sin servidor gracias al backend WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con WebGPU: requiere un navegador con soporte WebGPU y una GPU compatible; el runner procesa una secuencia cada vez.
- VRAM estimada: no disponible. El peso por experimento y pliegue no se detalla; el repositorio completo ocupa 5,6 GB, pero solo se descarga el artefacto del modelo elegido.
- GPU recomendadas: no disponible. Al ejecutarse en WebGPU, depende del soporte del navegador y del driver; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: runner `bpnet-wgsl@1` de GenomeSpy (WebGPU, no incluido en el repo) y ONNX Runtime mediante `genome-spy/BPNet-ONNX`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPNet-WebGPU | Pesos BPNet para runner WebGPU | Secuencia de 2.114 bases + controles opcionales | Perfil 2x1.000 + log count | MIT | Hugging Face, repo de 5,6 GB |
| BPNet-ONNX | Pesos BPNet en ONNX | Igual que BPNet-WebGPU | Igual que BPNet-WebGPU | no disponible | Hugging Face (`genome-spy/BPNet-ONNX`) |
| Modelos originales Kundaje Lab | BPNet originales | Igual que BPNet-WebGPU | Igual que BPNet-WebGPU | no disponible | Hugging Face (`kundajelab`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso fuera de prediccion genomica queda fuera de su proposito.
- Los archivos `.bin` solo funcionan con el runner `bpnet-wgsl@1` de GenomeSpy, cuyo codigo no esta incluido en el repositorio.
- El runner procesa una secuencia cada vez, lo que limita el throughput en comparacion con inferencia por lotes.
- Las predicciones estan referidas a la referencia humana hg38 y a las 1.000 bases que empiezan en la posicion 557 de la entrada.
- El uso de controles a cero (modo solo secuencia) puede degradar la calibracion del conteo total frente a disponer de controles reales.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de la distribucion de los datos de ENCODE.
- La licencia MIT cubre los pesos; los detalles y citas de los modelos originales estan en `original-metadata.tar.gz` y deben revisarse antes de uso comercial o publicacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria visible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/genome-spy/BPNet-WebGPU
- Variante ONNX: https://huggingface.co/genome-spy/BPNet-ONNX
- Modelos originales del Kundaje Lab: https://huggingface.co/kundajelab
