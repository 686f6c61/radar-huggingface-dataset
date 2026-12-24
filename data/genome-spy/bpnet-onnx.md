# genome-spy/BPNet-ONNX

## Resumen

BPNet-ONNX es un repositorio de modelos ONNX derivados de BPNet, la red neuronal convolucional de la Kundaje Lab para predecir la union de factores de transcripcion a ADN a partir de datos ChIP-seq de ENCODE. El repositorio, publicado por genome-spy, empaqueta 11 695 modelos en formato ONNX: cinco folds por cada uno de los 2 339 experimentos disponibles. Resuelve el problema de llevar modelos de genomica profunda a entornos de produccion y navegador sin depender de TensorFlow, gracias a ONNX Runtime en Python y ONNX Runtime Web con WebGPU o WASM.

La relevancia actual del proyecto es doble: por un lado, estandariza una familia grande de modelos de biologia computacional en un formato portable e interoperable; por el otro, habilita inferencia en cliente (navegador) sobre secuencias de ADN, algo poco comun en modelos de genomica. Los modelos originales provienen de la Kundaje Lab y usan datos de ENCODE; el repositorio conserva en `source/` las descripciones y resultados originales.

El input es una secuencia de ADN codificada en cuatro canales float32 (A, C, G, T) de longitud 2 114 bases, junto con controles opcionales de perfil (1000 posiciones, hebra plus y minus) y totales de control. La salida son logits por posicion para 1 000 bases (que comienzan 557 bases dentro de la secuencia de entrada, en coordenadas humanas hg38) y un log del conteo total en escala natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPNet (red neuronal convolucional, CNN) para prediccion de perfiles ChIP-seq, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 2 114 bases de ADN y salida de 1 000 posiciones |
| Tipos de cuantizacion | no disponible (pesos ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo sobre secuencias de ADN, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos son BPNet exportados a ONNX. BPNet es una arquitectura convolutional disenada para predecir perfiles de union de factores de transcripcion a resolucion de base a partir de secuencias de ADN; originalmente se entrena sobre datos ChIP-seq de ENCODE. En este repositorio se conservan 2 339 experimentos y cinco folds por experimento, es decir, 11 695 modelos en total, cada uno en formato ONNX para ejecucion mediante ONNX Runtime.

La interfaz de entrada/salida del modelo es: `sequence` de forma `[N, 4, 2114]` con codificacion one-hot en orden A, C, G, T (las bases desconocidas se codifican como cuatro ceros); `profile_controls` de forma `[N, 2, 1000]` con conteos de control por posicion en hebras plus y minus; `count_controls` de forma `[N, 2]` con logaritmos naturales de los totales de control. Las salidas son `profile_logits` (`[N, 2, 1000]`) y `log_counts` (`[N, 1]`), donde el conteo total es compartido entre ambas hebras.

No se documentan en la model card datos concretos sobre tokens de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones adicionales; remite a la Kundaje Lab y a la carpeta `source/` del repositorio para detalles originales.

## Capacidades

- Prediccion de union de proteinas a ADN (ChIP-seq) a partir de secuencias de ADN de 2 114 bases.
- Prediccion de perfiles por posicion en hebras plus y minus (1 000 bases de salida).
- Prediccion de conteo total (log natural) compatible con normalizacion de controles.
- Manejo de controles experimentales (`profile_controls` y `count_controls`) o prediccion solo con secuencia (controles a cero).
- Ejecucion via ONNX Runtime en Python y via ONNX Runtime Web en navegador (WebGPU o WASM).
- Cobertura de 2 339 experimentos con cinco folds por experimento para ensamblado o validacion cruzada.
- Manifest (`accepted-manifest.json`) para descubrir modelos y rutas de artefactos.
- No contempla generacion de texto, vision, tool calling ni agentes multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Variante de efecto funcional en region no codificante: puntuar cambios puntuales en secuencias candidatas usando `sequence` y comparando senales predichas en `profile_logits` y `log_counts`; el modelo da perfiles de union por base para priorizar variantes.
- Analisis de accesibilidad y union en navegador: integrar ONNX Runtime Web con WebGPU para evaluar secuencias de ADN directamente en una aplicacion web sin back-end, usando las 2 114 bases de contexto.
- Priorizacion de experimentos ENCODE: consultar `accepted-manifest.json` y ejecutar el modelo correspondiente al factor de transcripcion y condicion celular de interes, usando los cinco folds para estimar incertidumbre.
- Evaluacion de motivos de union: usar la salida `profile_logits` por posicion para inspeccionar la contribucion local de cada base dentro de la ventana de 1 000 posiciones desplazada 557 bases respecto al inicio.
- Integracion de controles reales: alimentar `profile_controls` y `count_controls` con conteos ChIP-seq medidos para obtener predicciones calibradas frente a condiciones experimentales concretas.
- Prediccion solo con secuencia: en escenarios donde no hay controles disponibles, rellenar con ceros y obtener una prediccion base de union, util en cribados masivos de disenos sinteticos.
- Portabilidad reproduceible en pipelines bioinformaticos: al estar en ONNX, los modelos pueden embeberse en flujos Python existentes y versionarse con el SHA del repositorio via `huggingface_hub`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,5 GB en total pero contiene 11 695 modelos; el tamano de un artefacto ONNX individual no se especifica en la informacion.
- GPU recomendadas: no disponible; los ejemplos oficiales usan `CPUExecutionProvider`.
- Cabe en GPU de consumo: si, con la precaucion de que el tamano individual de cada fold no esta documentado; el soporte de WebGPU/WASM indica que el diseno apunta a GPUs integradas y navegador.
- Opciones de despliegue: ONNX Runtime (Python, `CPUExecutionProvider` y otros providers no listados), ONNX Runtime Web con WebGPU o WASM.
- Latencia y throughput estimados: no disponible.
- Otros requisitos: `huggingface_hub`, `onnxruntime` y `numpy` para el ejemplo en Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPNet-ONNX (genome-spy) | no disponible | 2 114 bases de ADN | ONNX | MIT | Hugging Face (genome-spy/BPNet-ONNX) |
| BPNet original (Kundaje Lab) | no disponible | 2 114 bases de ADN | no disponible en la informacion | no disponible en la informacion | Hugging Face (kundajelab) y `source/` del repo |
| Otros modelos de union TF (p. ej. de la misma categoria) | no disponible | no disponible | no disponible | no disponible | no disponible |

El rival directo es el BPNet original de Kundaje Lab, del que este repositorio es una reexportacion a ONNX; no se dispone de comparativas cuantitativas entre ambos en la informacion proporcionada. No se conocen otras alternativas comparables con detalle suficiente en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta idiomas ni generacion de lenguaje; su dominio son secuencias de ADN con la codificacion A, C, G, T.
- La salida esta en coordenadas humanas hg38 y la ventana de 2 114 bases produce 1 000 posiciones de perfil desplazadas 557 bases; usar fuera de ese encuadre exige adaptar la interpretacion.
- Las bases desconocidas se codifican como cuatro ceros; secuencias con bases no canonicas pueden degradar las predicciones.
- Los controles son opcionales; usar ceros (prediccion solo con secuencia) reduce la calibracion frente a condiciones experimentales reales.
- Se recomienda usar los cinco folds y, cuando sea posible, los controles medidos; no se documentan metricas de evaluacion propias en la model card.
- El repositorio es grande (8,5 GB) y agrupa 11 695 modelos; descargar unicamente el artefacto necesario mediante el manifest es relevante para evitar transferencias innecesarias.
- Licencia MIT para los pesos; los datos de origen ENCODE y los modelos originales de Kundaje Lab pueden tener sus propios terminos que conviene revisar en `source/`.
- Riesgo de sobreinterpretacion biologica: las predicciones de union deben contrastarse con ensayos experimentales; la documentacion no reporta tasas de falsos positivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/genome-spy/BPNet-ONNX
- Kundaje Lab en Hugging Face: https://huggingface.co/kundajelab
- ONNX Runtime (documentacion): no disponible en la informacion proporcionada
- Paper original de BPNet: no disponible en la informacion proporcionada
- Datos ENCODE: no disponible (solo se mencionan como origen de datos)
- Folder `source/` del repositorio: descripciones y resultados originales de los modelos (ruta interna, no enlace externo)
