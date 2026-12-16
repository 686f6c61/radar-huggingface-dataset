# chhatramani/ankascan-onnx

## Resumen

AnkaScan v0.2 es un conjunto de dos grafos ONNX orientados al reconocimiento de marcas manuscritas (dígitos) en celdas numéricas de tablas con renglones, desarrollado por Chhatramani Yadav. No es un modelo de lenguaje: se compone de una CNN de dígitos que propone marcas y una CRNN de celda completa que detecta discrepancias entre lecturas, pensadas para su uso en digitalización asistida de formularios y tablas manuscritas en escritura devanagari y occidental.

El modelo está empaquetado en formato ONNX con pesos muy reducidos (324.512 bytes para `digits.onnx` y 285.092 bytes para `sequence.onnx`), lo que permite inferencia local en navegador o dispositivos de bajos recursos. Soporta los idiomas nepalí (ne) y inglés (en), y se distribuye con un espacio de demostración en Hugging Face y un repositorio de código en GitHub.

Su relevancia radica en el enfoque híbrido de doble lector con marcado de discrepancias: en lugar de asumir lecturas automáticas fiables, el sistema señala celdas donde la CNN y la CRNN no coinciden para que un docente revise manualmente. El autor advierte explícitamente que el modelo no califica trabajos y que toda entrada debe ser revisada por un docente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos grafos ONNX: CNN de dígitos (digits.onnx) y CRNN de secuencia (sequence.onnx) con decodificación CTC |
| Parametros totales | No disponible (pesos de 324.512 bytes y 285.092 bytes respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje). Entrada CNN: 28×28; entrada CRNN: 24×88 con 22 pasos temporales |
| Tipos de cuantizacion | No disponible (grafos ONNX en float32) |
| Idiomas soportados | Nepalí (ne), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | ONNX (grafos directos o bundle `weights.json` con base64 y SHA-256) |

## Arquitectura y entrenamiento

El sistema combina dos componentes independientes. `digits.onnx` es una CNN que recibe recortes de 28×28 en float32 y produce 20 logits: los dígitos occidentales 0–9 seguidos de los dígitos nepalíes ०–९. `sequence.onnx` es una CRNN que recibe celdas de 24×88 y emite 22 pasos temporales con clase blank 0 y clases de dígito 1–10, decodificadas mediante CTC. El preprocesamiento (tinta clara sobre fondo negro, normalización a [0,1]) y la decodificación CTC están implementados en `app/core.mjs`.

El entrenamiento de la CNN se realizó sobre datos de UCI Devanagari Handwritten Character Dataset (DHCD, licencia CC BY 4.0) y MNIST, con recortes de dígitos normalizados, redimensionados y recompuestos. La CRNN se entrenó sobre 60.000 cadenas simuladas. El autor indica que la evaluación se realizó con script especificado, y que las fotografías de aula, escritores independientes y tasas de corrección docente quedan sin probar.

## Capacidades

- Reconocimiento de dígitos manuscritos occidentales (0–9) y nepalíes (०–९) mediante CNN.
- Lectura de secuencias de dígitos en celdas de tablas mediante CRNN con decodificación CTC.
- Detección de discrepancias entre ambos lectores para marcar celdas que requieren revisión humana.
- Procesamiento local offline (la aplicación no envía datos a servidores).
- Soporte de dos idiomas de escritura: nepalí y occidental.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Digitalización asistida de boletines de notas manuscritos: la CNN propone cada dígito y la CRNN verifica la secuencia completa de la celda; las discrepancias se marcan para revisión docente antes de introducir la nota en el sistema.
- Extracción de puntuaciones en tablas de exámenes con renglones: el sistema procesa celdas de 24×88 y devuelve secuencias de dígitos con aviso de error en los casos donde los dos lectores no coinciden.
- Aplicaciones web offline de corrección asistida: los grafos ONNX de menos de 350 KB cada uno pueden ejecutarse en navegador mediante ONNX Runtime Web sin conexión.
- Procesamiento de formularios en contextos con conectividad limitada: la inferencia local evita el envío de datos de estudiantes a servidores externos.
- Herramientas de apoyo a docentes para pre-rellenado de actas: el modelo propone lecturas y el docente confirma o corrige cada entrada, reduciendo el tiempo de transcripción manual.
- Investigación sobre OCR de dígitos devanagari: el bundle `weights.json` con verificación SHA-256 facilita la reproducción de resultados sobre el conjunto `chhatramani/ankascan-bench`.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| CNN sobre UCI Devanagari (script especificado) | 2.993/3.000 aciertos |
| CNN sobre MNIST (script especificado) | 9.928/10.000 aciertos |
| CRNN sobre cadenas estándar simuladas | 2.649/3.000 exactas |
| CRNN sobre cadenas congestionadas simuladas | 2.505/3.000 exactas |
| Páginas simuladas frescas (100 páginas) | 2.427/2.500 celdas y 428/500 filas completas correctas |
| Errores sin aviso OCR en páginas simuladas | 8 de los errores no llevaban aviso |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor señala que las fotografías de aula reales, escritores independientes y tasas de corrección docente no han sido evaluadas.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB para ambos grafos ONNX en float32 (324 KB + 285 KB de pesos más buffers de activación).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, integradas) es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos móviles o navegadores.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/Web, C++), ejecución en navegador mediante ONNX Runtime Web, o carga directa de los grafos ONNX desde el repositorio de GitHub.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de los grafos se espera inferencia en milisegundos en CPU.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo no califica trabajos: solo lee marcas manuscritas y marca discrepancias.
- Toda entrada debe ser revisada por un docente; el autor desaconseja la introducción automática de notas.
- Evitar el uso con datos privados de estudiantes; la aplicación offline procesa localmente, pero el modelo no está diseñado para entornos con requisitos de privacidad no verificados.
- Las fotografías de aula reales, escritores independientes y tasas de corrección docente no han sido probadas.
- En la evaluación sobre páginas simuladas, 8 errores no generaron aviso OCR, por lo que el marcado de discrepancias no es exhaustivo.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- El alcance se limita a dígitos en celdas de tablas con renglones; no reconoce letras, palabras ni otro tipo de contenido.
- Los datos de entrenamiento incluyen UCI DHCD (CC BY 4.0) y MNIST, con posibles sesgos heredados de esos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/ankascan-onnx
- Space de demostración: https://huggingface.co/spaces/chhatramani/AnkaScan
- Repositorio GitHub: https://github.com/chhatramani01/ankascan-onnx
- Grafo digits.onnx: https://github.com/chhatramani01/ankascan-onnx/raw/acc2a43f4f2531af4ed0ff32696b0feb694232bc/app/digits.onnx
- Grafo sequence.onnx: https://github.com/chhatramani01/ankascan-onnx/raw/acc2a43f4f2531af4ed0ff32696b0feb694232bc/app/sequence.onnx
- Dataset de evaluación: https://huggingface.co/datasets/chhatramani/ankascan-bench
- UCI Devanagari Handwritten Character Dataset: https://doi.org/10.24432/C5XS53
