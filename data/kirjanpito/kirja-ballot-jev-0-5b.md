# kirjanpito/kirja-ballot-jev-0.5B

## Resumen

kirja-ballot-jev-0.5B es un modelo de clasificacion de texto en finlandes desarrollado por kirjanpito (el proyecto kirja) para sugerir la cuenta contable de gasto correspondiente a una compra dentro de un plan de cuentas finlandes. Parte de Ballot Jev 0.5B, un modelo base derivado de Qwen2.5-0.5B, que se ha afinado con LoRA (rango 16) y una cabeza de decision especifica para puntuar cada opcion de la lista de cuentas.

El modelo resuelve un problema concreto de automatizacion contable: dado el nombre de un proveedor y, opcionalmente, una descripcion del articulo, elegir entre cientos de cuentas del plan contable de pequenas empresas y entidades publicas finlandesas. Se integra en kirja, un software de contabilidad de codigo abierto que se ejecuta localmente sin conexion, con pesos de unos 2 GB y soporte de inferencia en CPU o CUDA.

Es relevante porque demuestra que un modelo de 0,5B parametros, afinado de forma cuidadosa y con una cabeza de decision especializada, puede igualar o acercarse a modelos bastante mayores en una tarea acotada y de dominio: 74 de 99 aciertos frente a 80 de 99 de un modelo Gemma de mayor tamano, con una ventana de puntuacion ordenada invariante y un coste de despliegue muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, base Ballot Jev 0.5B) con adaptadores LoRA y cabeza de decision |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B; no disponible el desglose exacto de parametros con LoRA y cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que se ofrece en precision FP32 y que "aun no esta cuantizado") |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato de checkpoint Ballot (repositorio PyTorch, ~2,5 GB en disco) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-0.5B, adaptado en los pesos de Ballot Jev 0.5B, y se ha afinado con LoRA de rango 16 junto a una cabeza de decision que puntua cada cuenta del plan contable de forma independiente a partir del mismo contexto (compra y pregunta). La eleccion final es la cuenta con mayor puntuacion; la confianza se define como la proporcion de probabilidad de la cuenta top sobre el total asignado a todas las opciones. La evaluacion de los adaptadores LoRA y la cabeza se hizo conjuntamente durante dos epocas, con tamano de lote de 32 y tasas de aprendizaje pico de 6e-5 (LoRA) y 1,5e-4 (cabeza), reteniendo el checkpoint con mayor precision de validacion tras al menos una epoca completa (aproximadamente 1,75 epocas).

Los datos de entrenamiento provienen del pipeline de entrenamiento de kirja y suman 9.908 ejemplos elaborados a partir de datos de compras publicos publicados por 60 ayuntamientos y otros organismos publicos finlandeses, con algunos proveedores anadidos manualmente. No se usaron libros contables de usuarios de kirja. Los datos originales tenian licencias CC BY 4.0 y CC0 y fueron filtrados, combinados y transformados para formar los ejemplos. En el conjunto completo de 260 pruebas, el modelo afianzado con LoRA y cabeza acierta 194 veces, frente a 176 del solo modelo base.

## Capacidades

- Clasificacion de compras en cuentas de gasto de un plan contable finlandes, puntuando todas las opciones de forma independiente y devolviendo la de mayor puntuacion con una confianza calculada como proporcion de probabilidad.
- Invarianza al orden de las cuentas: invertir el orden de la lista de cuentas no cambio las 260 elecciones de prueba.
- Entrada de prompt con nombre de proveedor, descripcion de articulo opcional, pregunta en finlandes y lista etiquetada de cuentas (formato de lista).
- Modelo de decision de dominio especifico (contabilidad y compras del sector publico finlandes), no orientado a generacion libre de texto.
- Soporte de ejecucion local offline con PyTorch en CPU o CUDA; el repositorio incluye un cargador en Python (predict.py) y requirements.txt.
- Confianza calibrada de forma aproximada: utilizable como filtro para priorizar revisiones humanas, con advertencias explicitas del autor sobre sobreconfianza.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multimodales; no es un modelo generativo de chat.

## Casos de uso

- Contabilidad automatica en software local: kirja y herramientas similares pueden integrar el modelo para sugerir la cuenta de cada compra a partir del proveedor y la descripcion, manteniendo los datos en el equipo del usuario.
- Priorizacion de revision contable: el contador puede ordenar las compras pendientes por confianza y revisar primero las que tienen confianza baja, dejando las de confianza alta (>=90 %) para validacion rapida, ya que en la prueba 45 de 46 sugerencias con >=90 % fueron correctas.
- Autocompletado en facturas y justificantes: con la descripcion del proveedor y del articulo, sugerir la cuenta de gasto antes de que el usuario la elija manualmente en un formulario contable.
- Clasificacion masiva de compras publicas: tratar lotes de facturas de munincipalidades y organismos publicos, un dominio para el que el modelo se entreno especificamente (datos de 60 entidades publicas finlandesas).
- Filtrado y triaje en pipelines contables: usar el modelo como primera etapa y derivar a revision humana solo las compras con confianza por debajo del umbral o cuando el plan contable sea poco habitual.
- Sistemas de contabilidad para pequenas empresas en Finlandia: como asistente offline de clasificacion de gastos, con la cautela de que el autor no entrenó con categorias habituales como combustible, formacion, salud, salarios, impuestos o compras extranjeras.
- Evaluacion comparativa de modelos pequenos: util como caso practico para medir si un modelo de 0,5B especializado compite con modelos de miles de millones de parametros en una tarea de decision acotada.

## Benchmarks y rendimiento

El autor evalua 99 vendedores finlandeses retirados del entrenamiento (una prueba por vendedor) con los planes de cuentas propios de kirja:

| Metrica | kirja-functiongemma-270m | Este modelo | kirja-gemma-4-E2B |
|---|---|---|---|
| Cuenta correcta (99 vendedores) | 68 de 99 | 74 de 99 | 80 de 99 |
| Confianza >= 90 % | 41, de las que 39 correctas | 46, de las que 45 correctas | 51, todas correctas |
| Confianza >= 95 % | 30, todas correctas | 41, de las que 40 correctas | 42, todas correctas |
| Cuenta correcta en top-3 | no disponible | 96 de 99 | no disponible |

En un conjunto separado de 117 vendedores de validacion, a 95 % de confianza, 62 de 64 sugerencias fueron correctas. En la prueba completa de 260 ejemplos (incluidos planes contables modificados), el modelo acierta 194 de 260; a confianza >=95 % acierta 117 de 127. El autor advierte de que no pudo verificar que los 99 ejemplos fueran identicos entre modelos, aunque los resultados de Gemma provienen de las model cards publicadas de kirja.

## Requisitos de hardware

- Inferencia en FP32 como ofrece el repositorio: pesos de aproximadamente 2 GB, mas overhead de activaciones y contexto; el autor no publica cifras de VRAM exactas.
- Cabe en GPU de consumo: en CUDA cualquier GPU con al menos ~4-6 GB de memoria libre (por ejemplo RTX 3060 12 GB, RTX 4060, RTX 4090) y tambien en CPU de escritorio para inferencia por lotes pequenos.
- Despliegue admitido segun la informacion disponible: PyTorch con el cargador incluido (`predict.py`) y un `requirements.txt`; el autor indica que funciona sin conexion en CPU o CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta release (formato de checkpoint Ballot no cuantizado).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: repositorio de 2,5 GB en disco, descargable con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Cuenta correcta (99 vendedores) | Licencia |
|---|---|---|---|---|---|
| kirja-ballot-jev-0.5B (este) | 0,5B | Clasificacion contable (fi) | no disponible | 74 de 99 | Apache 2.0 |
| kirja-functiongemma-270m-GGUF | 270M | Clasificacion contable (fi) | no disponible | 68 de 99 | no disponible en la informacion |
| kirja-gemma-4-E2B-GGUF | E2B (Gemma 4) | Clasificacion contable (fi) | no disponible | 80 de 99 | no disponible en la informacion |

Comparado con los dos modelos de kirja para la misma tarea, este modelo queda entre ambos: supera a functiongemma-270m en acierto bruto y en cobertura a confianza alta, y queda por detras de gemma-4-E2B (80 frente a 74 aciertos), aunque con una diferencia menor que la que sugiere el tamanio. Ventaja principal: licencia Apache 2.0 y formato PyTorch no cuantizado, con un despliegue de 0,5B y ~2 GB de pesos. Desventaja: los alternativos se distribuyen en GGUF (formato listo para llama.cpp y Ollama), mientras que este solo se ofrece en formato Ballot FP32.

## Limitaciones y advertencias

- Prueba pequena y sesgo de dominio: el conjunto de evaluacion tiene 99 vendedores y se basa en compras del sector publico; los resultados pueden diferir en pequenas empresas.
- Sesgo de datos: el nombre del proveedor puede aportar poca informacion para elegir la cuenta y algunas descripciones de articulos fueron generadas artificialmente.
- Cobertura de categorias limitada: el entrenamiento no cubrio combustible, gastos de formacion, sanidad, salarios, impuestos ni compras del extranjero.
- Sobreconfianza: el modelo elige siempre una cuenta y su confianza puede ser excesiva; en la prueba completa de 260 ejemplos, 117 de 127 sugerencias con confianza >=95 % fueron correctas (es decir, 10 errores).
- Necesidad de revision humana: el propio autor indica que una persona debe comprobar cada sugerencia; no debe usarse como unica fuente para asientos contables.
- Idioma unico: solo finlandes (fi). No debe esperarse rendimiento en otros idiomas.
- Restricciones de distribucion: aunque la licencia es Apache 2.0, los pesos derivan de Ballot Jev 0.5B y Qwen2.5-0.5B, por lo que conviene revisar NOTICE y las licencias de esos modelos base antes de redistribuir.
- Formato de pesos no estandar: la release usa el formato de checkpoint Ballot, sin cuantizacion GGUF ni integracion documentada en servidores de inferencia habituales, lo que limita su despliegue en algunas infraestructuras.
- Ausencia de tool calling, agentes y capacidades generativas generales; no es adecuado para tareas fuera de la clasificacion contable en finlandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirjanpito/kirja-ballot-jev-0.5B
- Modelo base (Ballot Jev 0.5B): https://huggingface.co/vigneshlabs/ballot-jev-0.5b
- Modelo base de segunda generacion (Qwen2.5-0.5B): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Proyecto kirja (software de contabilidad): https://github.com/codemasteroy/kirja
- Pipeline de entrenamiento de kirja: https://github.com/codemasteroy/kirja/tree/2d7cbf3e7bfc2659ad5534008adb63d0bc4c881e/training
- Alternativa comparable: https://huggingface.co/kirjanpito/kirja-functiongemma-270m-GGUF
- Alternativa comparable: https://huggingface.co/kirjanpito/kirja-gemma-4-E2B-GGUF
