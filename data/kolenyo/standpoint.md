# kolenyo/standpoint

## Resumen
Standpoint es una conversión a ONNX y cuantización a 4 bits del modelo TripoSR de Tripo AI y Stability AI, orientada a reconstrucción de forma 3D a partir de una sola imagen (image-to-3D) ejecutada íntegramente en el navegador mediante ONNX Runtime Web y WebGPU. El modelo lo publica el usuario kolenyo como artefacto de soporte para la herramienta Standpoint del Human Rights Center Investigations Lab de UC Berkeley, que añade coches, contenedores y otros objetos extraídos de fotografías a escenas 3D sin subir nunca la imagen a un servidor.

La aportación principal no es arquitectónica sino de despliegue: los pesos originales de TripoSR se han reducido de 32 a 4 bits (aproximadamente 7 veces menos tamaño, 0,2 GB de repositorio), se ha precalculado todo lo que no depende de la imagen de entrada y se ha eliminado la predicción de color, de modo que la salida es únicamente geometría. Según la model card, en seis objetos recortados de fotografías callejeras la forma reconstruida conserva entre el 91 % y el 97 % del volumen respecto al modelo original.

Es relevante ahora porque demuestra un flujo de inferencia 3D generativa completamente local en cliente (privacidad por diseño, sin backend GPU), con una huella de 241 MB para el codificador de imagen y 0,2 MB para el decodificador de ocupación, lo que permite integrar reconstrucción monocular en aplicaciones web de investigación y documentación.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de TripoSR (transformer de triplanos con codificador de imagen y campo de ocupación) |
| Parametros totales | No disponible (pesos cuantizados a 4 bits; repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 512x512) |
| Tipos de cuantizacion | 4 bits (operación `MatMulNBits` de ONNX Runtime) |
| Idiomas soportados | No disponible (modelo de imagen a 3D, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`picture.onnx` de 241 MB, `spots.onnx` de 0,2 MB) |

## Arquitectura y entrenamiento
El modelo es una conversión de `stabilityai/TripoSR`, que reconstruye geometría 3D a partir de una imagen mediante una representación de triplanos (tres mapas de 40 canales a 64x64) seguida de una consulta de ocupación punto a punto. En esta versión la inferencia se ha partido en dos grafos ONNX: `picture.onnx` recibe la imagen normalizada [1, 3, 512, 512] con el objeto aislado sobre fondo gris (0,5) y devuelve los triplanos `planes` [3, 40, 64, 64]; `spots.onnx` recibe coordenadas [n, 120] y devuelve un valor `inside` [n] por punto, donde valores por encima de 0 indican interior del objeto. La extracción de la superficie a partir de los triplanos se realiza fuera del modelo, en `objects.js` de la herramienta Standpoint.

No se ha reentrenado el modelo: la model card indica que solo cambió la precisión numérica (de 32 a 4 bits) y que se precalculó una vez todo lo que no depende de la imagen. Se descartó la predicción de color de TripoSR, por lo que la salida es exclusivamente forma. No se dispone de información sobre el dataset, el número de tokens de entrenamiento ni sobre fases de RLHF o DPO para el modelo base en la información proporcionada.

## Capacidades
- Reconstrucción de forma 3D (malla o campo de ocupación) a partir de una única fotografía en color.
- Inferencia local en navegador con ONNX Runtime Web (WebGPU), sin envío de la imagen a servidores.
- Segmentación implícita por el modelo de ocupación: la consulta `inside` determina si un punto pertenece al objeto.
- Integración en escenas 3D: el modelo aporta la geometría; la posición y escala se derivan de la cámara y del contorno de la fotografía.
- Salida solo de geometría (sin color ni textura).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, modo thinking ni capacidades de audio o visión general.

## Casos de uso
- Documentación de escenas en investigación: reconstrucción de vehículos, contenedores y objetos de una fotografía para incorporarlos a una escena 3D reconstruida, con la ventaja de que la imagen original no sale del equipo del investigador.
- Análisis de proximidad y oclusión en 3D: una vez situada la geometría en la escena, el analista puede comprobar relaciones espaciales entre objetos marcados como inferidos.
- Herramientas web de privacidad por diseño: al ejecutarse con WebGPU en el cliente, encaja en entornos con restricciones legales o de protección de datos donde no se permite subir pruebas fotográficas.
- Visualización rápida de hipótesis de volumen: el modelo concreta qué parte de las dimensiones es una inferencia (marcada por la herramienta) y qué parte procede del contorno visible, útil para discusiones entre analistas.
- Prototipado de visores 3D ligeros: el tamaño de 241 MB permite cargar el modelo en un visor web sin infraestructura GPU dedicada.
- Medición aproximada de objetos con vehículos y personas: la model card cita una evaluación sobre 103 vehículos y personas reales, cuyos resultados y errores se documentan en el README de Standpoint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la coincidencia volumétrica con el modelo original: entre el 91 % y el 97 % en seis objetos recortados de fotografías callejeras.

## Requisitos de hardware
- Inferencia en cliente: navegador con ONNX Runtime Web 1.31 y WebGPU habilitado; sin GPU dedicada en servidor.
- Tamaño de pesos: `picture.onnx` 241 MB y `spots.onnx` 0,2 MB en cuantización de 4 bits.
- VRAM estimada: no disponible; cabe en iGPUs y GPUs de consumo actuales al cargar 241 MB de pesos, aunque no se especifica el consumo de activaciones.
- GPU recomendadas: no disponibles en la fuente; el requisito real es soporte de WebGPU y de la operación `MatMulNBits`.
- Despliegue: ONNX Runtime Web (WebGPU); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Standpoint (kolenyo/standpoint) | No disponible (repo 0,2 GB, 4 bits) | Imagen 512x512; salida triplanos 3x40x64x64 + campo de ocupación | 91-97 % de volumen común con TripoSR en 6 objetos | MIT | ONNX en navegador (WebGPU) |
| stabilityai/TripoSR | No disponible | Imagen 512x512 | Modelo de referencia, precisión 32 bits | MIT | PyTorch, Hugging Face |
| Otras alternativas image-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias
- El modelo "adivina": inventa la parte del objeto que la fotografía no muestra; su salida debe tratarse como inferencia y no como medición.
- La reconstrucción solo aporta forma; la posición y el tamaño en la escena provienen de la cámara y del contorno de la imagen, no del modelo.
- El objeto debe ocupar aproximadamente la mitad de la imagen. Con el ejemplo de los autores (85 % del encuadre), los coches vistos de frente o de espaldas salieron con un tercio de su longitud real.
- Requiere la operación `MatMulNBits` de ONNX Runtime; sin esa operación o sin WebGPU la inferencia no funciona.
- Sin predicción de color ni textura, y sin capacidades de texto, tool calling o multilingües.
- Licencia MIT (Copyright (c) 2024 Tripo AI & Stability AI) con obligación de citar a los autores del modelo base.
- Al tratarse de un artefacto de la herramienta Standpoint, no se documentan sesgos ni tasas de alucinación independientes; el análisis de lo que falla en 103 vehículos y personas está en el README de la herramienta enlazada.

## Enlaces
- Hugging Face: https://huggingface.co/kolenyo/standpoint
- Modelo base: https://huggingface.co/stabilityai/TripoSR
- Herramienta Standpoint: https://hrcberkeley.github.io/investigations_lab/tools/standpoint/
- Descripción técnica de Standpoint: https://github.com/hrcberkeley/investigations_lab/blob/main/tools/standpoint/README.md
- Código de extracción de superficie: https://github.com/hrcberkeley/investigations_lab/blob/main/tools/standpoint/objects.js
- Paper: https://arxiv.org/abs/2403.02151 (TripoSR: Fast 3D Object Reconstruction from a Single Image, 2024)
