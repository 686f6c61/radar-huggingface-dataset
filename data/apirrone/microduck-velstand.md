# apirrone/microduck-velstand

## Resumen

microduck-velstand es una política de control robótico publicada por el usuario apirrone bajo el identificador apirrone/microduck-velstand. No se trata de un modelo de lenguaje: es un artefacto de inferencia en formato ONNX que implementa una política de comportamiento para un robot cuadrúpedo de tipo Microduck, con una interfaz muy concreta de 61 valores de observación como entrada y 14 consignas articulares como salida, ejecutándose a 50 Hz. El repositorio se publicó desde el entorno que el autor denomina Microduck Arena y se etiqueta como microduck-policy dentro de la librería microduck.

La relevancia de este artefacto es acotada y de nicho: sirve como pieza reproducible de una política de locomoción o control para una plataforma robótica concreta, y su interés principal reside en la integración en el ecosistema Microduck más que en capacidades generales de IA. El repositorio tiene un tamaño declarado de 0.0 GB, 26 descargas y ningún "like", lo que indica una publicación reciente y de baja difusión (creada en septiembre de 2026 y actualizada en octubre de 2026 según los metadatos).

La información publicada es mínima: la model card solo describe el contrato de entrada/salida y remite a un archivo manifest.json para la especificación completa, que no está disponible en la información proporcionada. No se documentan arquitectura interna, datos de entrenamiento, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control exportada a ONNX; estructura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observación de 61 valores por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con el contrato de la política |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la política. El artefacto se distribuye como un grafo ONNX (policy.onnx) acompañado de un manifest.json que define el contrato de la política, según indica la model card. La interfaz declarada es fija: 61 valores de observación como entrada y 14 objetivos articulares como salida, con una frecuencia de control de 50 Hz. No se especifica si la política se basa en un perceptrón multicapa, una red recurrente, un transformer pequeño u otra familia de modelos, ni el número de parámetros.

Tampoco hay datos sobre el proceso de entrenamiento: no se documentan el número de tokens o episodios, la composición del dataset, el simulador utilizado, ni si se emplearon técnicas de aprendizaje por refuerzo, imitación o ajuste fino. La referencia a la Microduck Arena sugiere un entorno de entrenamiento o evaluación propio del ecosistema Microduck, pero no se aportan detalles técnicos adicionales.

## Capacidades

- Control robótico en bucle cerrado: consume 61 valores de observación y emite 14 consignas articulares a 50 Hz, adecuado para control de bajo nivel en tiempo real.
- Política específica de plataforma: diseñada para el robot Microduck, no es un modelo generalista ni transferible sin validación.
- Inferencia vía ONNX: puede ejecutarse con los runtimes estándar de ONNX (ONNX Runtime, etc.) en CPU o GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingües: no aplica.
- No se documentan modos especiales (thinking mode, visión, audio) ni API de alto nivel; la integración depende del contrato definido en manifest.json.

## Casos de uso

- Control de locomoción en el robot Microduck: la política se carga en el runtime ONNX del robot y se invoca a 50 Hz con el vector de observación de 61 valores para producir las 14 consignas articulares, sustituyendo o complementando un controlador clásico.
- Evaluación comparativa en la Microduck Arena: al estar publicada desde ese entorno, puede emplearse como referencia o baseline frente a otras políticas del mismo ecosistema.
- Reproducción de experimentos: investigadores que trabajen con la plataforma Microduck pueden cargar el ONNX y el manifest para replicar el comportamiento publicado sin reentrenar.
- Integración en simuladores: el grafo ONNX puede ejecutarse dentro de un simulador físico que replique la interfaz de observación de 61 valores y las 14 articulaciones, para pruebas de robustez antes de desplegar en hardware.
- Despliegue en sistemas embebidos: al ser un único archivo ONNX de tamaño reducido (el repositorio declara 0.0 GB), es viable ejecutarlo en hardware de borde con ONNX Runtime, siempre que se cumpla el presupuesto de latencia de 20 ms por paso.
- Docencia y prototipado en robótica: sirve como ejemplo mínimo de política de control exportada a ONNX con un contrato de entrada/salida explícito, útil para enseñar el flujo de entrenamiento, exportación y despliegue.
- Pruebas de regresión de firmware: el par policy.onnx más manifest.json permite verificar que una nueva versión del firmware del robot respeta el contrato de observación y acción esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio se declara como 0.0 GB, lo que sugiere un modelo muy pequeño que probablemente quepa en memoria de CPU.
- GPU recomendadas: no disponibles; al ser una política de 50 Hz con entrada de 61 valores, es plausible su ejecución en CPU, pero no se documenta ningún requisito.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen, aunque por el tamaño del artefacto es probable que sí; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime es la vía natural dado el formato; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: el contrato exige 50 Hz (20 ms por paso), pero no se publican mediciones reales de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas Microduck comparables ni alternativas de la misma categoría con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Información muy escasa: no se documentan arquitectura, parámetros, entrenamiento ni evaluación, lo que impide valorar su calidad técnica.
- Licencia no disponible: no puede asumirse permiso para uso comercial, redistribución o modificación; es necesario contactar con el autor antes de cualquier uso en producción.
- Acoplamiento total a la plataforma Microduck: la interfaz de 61 observaciones y 14 articulaciones es específica; usarla en otro robot requiere adaptación y revalidación.
- Sin datos de robustez: no se han publicado pruebas ante perturbaciones, terreno variable, fallos de sensores o distribución fuera del entrenamiento.
- Riesgo de comportamiento impredecible fuera del dominio de entrenamiento: al no conocerse el dataset ni el simulador, no puede acotarse el régimen de validez de la política.
- Idiomas: no aplica, pero conviene señalar que no procesa texto ni instrucciones en lenguaje natural.
- Repositorio con 26 descargas y 0 "like": baja adopción y ausencia de validación comunitaria; no hay evidencia de uso en producción.
- El manifest.json, que contiene el contrato completo, no está disponible en la información proporcionada; sin él no puede verificarse la semántica exacta de las 61 observaciones y las 14 acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apirrone/microduck-velstand
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
