# irhamtri/ddcolor-onnx

## Resumen

DDColor ONNX es un conjunto de exportaciones a formato ONNX del modelo de coloreado automatico de imagenes DDColor (Kang et al., ICCV 2023), publicadas por el usuario irhamtri para su ejecucion en navegador mediante onnxruntime-web con aceleracion WebGPU. El modelo resuelve el problema de la colorizacion automatica: recibe una imagen en escala de grises (codificada como RGB con los canales cromaticos anulados) y predice los canales a y b del espacio CIE Lab, que se fusionan con la luminancia original para obtener una imagen a color.

El repositorio incluye tres variantes derivadas de los pesos oficiales de piddnad: DDColor-T (tiny, 123 MB), DDColor-L (paper, 470 MB) y DDColor-L artistic (470 MB, entrenado tambien con imagenes artisticas). El interes practico radica en que estas exportaciones han sido ajustadas para evitar los errores de color que produce un grafico completamente en float16 sobre WebGPU, manteniendo los operadores sensibles en float32. La licencia es Apache-2.0, igual que el codigo y los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de coloreado (DDColor, ICCV 2023); arquitectura interna concreta no detallada en la informacion disponible |
| Parametros totales | No disponible (variantes tiny y large segun pesos de origen; numero exacto no indicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada fija de 512 x 512 pixeles) |
| Tipos de cuantizacion | Exportacion ONNX mixta float16/float32 (pesos en float16, ciertos operadores en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (tres ficheros: 123 MB, 470 MB y 470 MB) |

## Arquitectura y entrenamiento

DDColor es un modelo de coloreado de imagenes presentado en ICCV 2023 (Kang y otros), disenado para predecir los canales cromaticos a y b en espacio CIE Lab a partir de la luminancia. Las exportaciones ONNX incluidas corresponden a tres variantes: `ddcolor-tiny-512-mixed.onnx` (pesos DDColor-T, 123 MB), `ddcolor-paper-512-mixed.onnx` (pesos DDColor-L del paper, 470 MB) y `ddcolor-artistic-512-mixed.onnx` (DDColor-L entrenado ademas con imagenes artisticas, 470 MB).

Los graficos se exportaron con el script `export.py` incluido en el repositorio. Los pesos se almacenan en float16, pero los operadores ReduceMean, Pow, Sqrt, LayerNormalization, Softmax, Erf, Div y Sub permanecen en float32. Esta mezcla es critica: un grafico enteramente en float16 produce errores de color de entre 14 y 27 niveles de gris frente a PyTorch en onnxruntime-web 1.22 y 1.31, mientras que el grafico mixto queda dentro de un nivel de gris. Ademas, los nodos Split se reescribieron como nodos Slice. Segun la model card, los pesos originales provienen de piddnad/DDColor-models y el entrenamiento utilizo ImageNet; los pesos artisticos emplearon tambien datos privados con muchas imagenes artisticas. No se detallan cifras de tokens, composicion del dataset ni metodos de ajuste como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Coloreado automatico de imagenes en escala de grises a partir de la luminancia CIE Lab.
- Entrada fija de tensor float32 de dimensiones 1 x 3 x 512 x 512 (RGB en rango 0 a 1 con a = b = 0).
- Salida float32 de dimensiones 1 x 2 x 512 x 512 con los canales a y b predichos (D65), que deben reescalarse y fusionarse con la luminancia a resolucion completa.
- Ejecucion en navegador mediante onnxruntime-web con WebGPU.
- Tres variantes con distinto equilibrio de calidad y rendimiento: tiny (rapida, 123 MB), paper (mayor calidad, 470 MB) y artistic (orientada a comics, ilustraciones y dibujos, 470 MB).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se mencionan capacidades de vision adicionales (deteccion, segmentacion) ni de audio.

## Casos de uso

- Colorizacion de fotografias historicas en el navegador: el modelo procesa imagenes de 512 x 512 y puede integrarse en una aplicacion web sin servidor backend gracias a WebGPU y onnxruntime-web, adecuado para archivos familiares o colecciones antiguas.
- Herramientas de edicion fotografica online: la salida de canales a y b permite fusionar con la luminancia a resolucion completa, de modo que un editor puede ofrecer un boton de "colorear" con control de saturacion y croma.
- Colorizacion de comics, ilustraciones y dibujos: la variante artistic tiene ajustes de croma mas contenidos y segun la model card es la mas adecuada para comics y dibujos, con escalado 1.0 y croma maximo 50.
- Restauracion de material de archivo en proyectos de digitalizacion: DDColor-T (123 MB) permite procesar lotes grandes con menor coste de memoria y tiempo, mientras que DDColor-L se reserva para piezas seleccionadas de mayor calidad.
- Aplicaciones educativas y demostraciones interactivas: al ejecutarse en el cliente con ONNX, sirve para mostrar conceptos de espacios de color Lab, croma y luminancia en talleres de vision por computador.
- Prototipado rapido de pipelines image-to-image: el formato ONNX permite probar el modelo en entornos sin PyTorch, como funciones serverless o entornos Node.js con onnxruntime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Como unica referencia cuantitativa, la model card indica que el grafico mixto float16/float32 queda dentro de un nivel de gris de error medio frente a PyTorch, mientras que un grafico completamente float16 presenta entre 14 y 27 niveles de gris de error en onnxruntime-web 1.22 y 1.31.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros, la variante tiny (123 MB) es apta para GPUs consumer modestas y la variante large (470 MB) requiere algo mas de memoria, aunque ambas entran con holgura en cualquier GPU integrada o dedicada actual al ejecutarse con WebGPU.
- GPU recomendadas: al estar orientadas a navegador con WebGPU, funcionan en GPUs consumer como RTX 4090, RTX 3060 o GPUs integradas modernas compatibles con WebGPU; para entornos de servidor no se indican GPUs especificas como A100 o H100.
- Cabe en GPU consumer: si, las tres variantes.
- Opciones de despliegue: onnxruntime-web (WebGPU) en navegador, y onnxruntime en Python o Node.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, habituales en modelos de lenguaje y no aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DDColor ONNX (irhamtri) | No disponible (tiny y large) | Entrada 512 x 512 | Sin benchmarks publicados | Apache-2.0 | Hugging Face (repo onnx) |
| DDColor original (piddnad) | No disponible | Entrada 512 x 512 | Resultados del paper ICCV 2023 no incluidos en la informacion disponible | Apache-2.0 | Hugging Face (piddnad/DDColor-models) |
| Otros modelos de coloreado | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado en la informacion disponible es el DDColor original en PyTorch, del que estas exportaciones derivan; no se han encontrado cifras de benchmarks de terceros en el material proporcionado.

## Limitaciones y advertencias

- Riesgo de coloraciones inexactas: los modelos entrenados con fotos "pintan mas color del que tienen las fotos"; por eso el uso en produccion exige aplicar escalado de canales a y b, limite de croma segun luminancia y desvanecido de color tenue, con ajustes especificos por variante.
- Las zonas oscuras pueden quedar cerca del neutro debido al limite de croma por luminancia, lo que puede perder color real en sombras.
- Las areas planas tienden a recibir tintes suaves; la model card recomienda umbrales de desvanecido mayores en zonas lisas (26 para tiny y paper, 22 para artistic).
- Exportacion defectuosa conocida: la exportacion de `ddcolor_modelscope.pth` se elimino porque producia manchas rosas y azules sobre fondos grises lisos; no debe utilizarse.
- Riesgo de alucinacion cromatica: el modelo inventa colores plausibles en objetos cuyo color real se desconoce, sin garantia de fidelidad historica.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con ImageNet y datos artisticos privados hereda la distribucion de esas fuentes.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia y se cumplan sus condiciones.
- La resolucion de entrada esta fijada en 512 x 512; las imagenes mayores requieren reescalar la salida de cromaticidad y fusionarla con la luminancia a resolucion completa.
- Para WebGPU, usar el grafico mixto y no fuerza float16 completa en todos los operadores, ya que produce desviaciones de color severas.
- El modelo no procesa texto ni idiomas, por lo que cualquier expectativa de capacidades linguisticas o agenticas no aplica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/irhamtri/ddcolor-onnx
- Pesos originales: https://huggingface.co/piddnad/DDColor-models
- Repositorio de codigo de DDColor: https://github.com/piddnad/DDColor
- Revision de los pesos originales: e9e7b527709c8aeb2f5e1bf701e72fd468a13baa
- Commit con la exportacion eliminada de modelscope: `82805083751b1b765da6b23d23d4f5006fe8ca83`
