# aivora-ai/atom-2

## Resumen

ATOM-2P es un modelo minimo de dos parametros implementado con PyTorch y publicado por el usuario `aivora-ai` en Hugging Face. Su unica funcion es aprender una transformacion afina concreta, f(x) = 3x + 7, mediante una capa lineal de un solo peso (`weight`) y un sesgo (`bias`). El repositorio se etiqueta con el pipeline `tabular-classification`, aunque tecnicamente no es un clasificador tabular sino un ajuste de regresion lineal de una variable.

El modelo tiene exactamente 2 parametros entrenables: peso 3.0 y sesgo 7.0. Se entreno con PyTorch sobre CUDA a partir de 100 muestras en JSONL de tipo float64, resolviendo el problema mediante minimos cuadrados lineales. El resultado reportado es un MSE de entrenamiento de 0 y un error maximo de aproximadamente 5.7e-14.

Su relevancia es mas conceptual que practica: forma parte de un proyecto llamado ATOM orientado a explorar como representar funciones matematicas mediante modelos de aprendizaje automatico extremadamente pequenos. No es un modelo de lenguaje ni tiene capacidades generativas; su utilidad se limita a demostrar el flujo completo de entrenamiento, guardado en safetensors y recuperacion de pesos en una arquitectura trivial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformacion lineal afina de una variable (una capa lineal) |
| Parametros totales | 2 (`weight` y `bias`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en float64 segun la model card |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT segun metadatos de Hugging Face; la model card incluye una nota contradictoria pidiendo especificar una licencia |
| Formato de pesos | safetensors (`atom-2p.1.safetensors`) |

## Arquitectura y entrenamiento

ATOM-2P no emplea un transformer, un MoE ni un modelo de estado recurrente. Consiste en una unica transformacion lineal de la forma f(x) = weight * x + bias, con dos parametros escalares entrenables. El objetivo declarado es aprender la funcion f(x) = 3x + 7.

El entrenamiento se realizo con PyTorch sobre dispositivo CUDA, usando 100 muestras en formato JSONL de tipo float64. El metodo de ajuste fue una solucion por minimos cuadrados lineales. La model card reporta un peso aprendido de 3.000000000000, un sesgo aprendido de 7.000000000000, un MSE de entrenamiento de 0 y un error maximo de entrenamiento del orden de 5.7e-14. Tambien se informan 10 de 10 pruebas rapidas superadas y 6 de 6 pruebas de generalizacion superadas. No se documenta el uso de RLHF, DPO ni tecnicas de optimizacion iterativa destacables; la resolucion es analitica por minimos cuadrados.

## Capacidades

- Ajuste y evaluacion de una funcion afina univariante f(x) = weight * x + bias.
- Prediccion de valores escalares a partir de una unica entrada numerica.
- Recuperacion directa de los dos parametros desde un archivo safetensors mediante `safetensors.torch.load_file`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas simbolicas avanzadas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues al no procesar lenguaje natural.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Demostracion didactica del ciclo completo de un modelo con PyTorch: permite ilustrar entrenamiento, serializacion en safetensors y carga de pesos con un ejemplo reproducible de dos parametros y salida conocida (`atom(10)` devuelve 37.0) para comparar con el valor esperado.
- Prueba de infraestructura de carga de safetensors: sirve para validar que un pipeline es capaz de descargar, autenticar y abrir un archivo safetensors minimo sin consumir apenas recursos.
- Test de integracion de un endpoint de inferencia: un servicio que reciba una entrada numerica y devuelva una salida escalar puede usarlo como caso de prueba controlado con salida determinista (3x + 7) para comprobar el enrutado y el formato de respuesta.
- Ejemplo de regresion con minimos cuadrados en formacion: su naturaleza analitica permite explicar por que una solucion cerrada reproduce exactamente los datos de entrenamiento cuando los datos no tienen ruido, frente a tecnicas iterativas.
- Verificacion de pipelines de evaluacion con tolerancias numericas: el error maximo reportado de aproximadamente 5.7e-14 proporciona una referencia concreta para comprobar el redondeo y la precision en float64 en entornos CUDA y CPU.
- Prueba de humo para registros de modelos pequenos: util para validar el proceso de publicacion y versionado en Hugging Face con un repositorio de tamano practicamente nulo y un README estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas del ajuste interno: peso aprendido 3.0, sesgo aprendido 7.0, MSE de entrenamiento 0, error maximo de entrenamiento de aproximadamente 5.7e-14, 10/10 pruebas rapidas superadas y 6/6 pruebas de generalizacion superadas.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente 0; solo dos escalares en memoria, por lo que el modelo cabe en cualquier CPU o GPU.
- GPU recomendadas: no aplica. El entrenamiento se hizo en CUDA, pero la inferencia no requiere acelerador.
- Cabe en GPU de consumo: si, en cualquier GPU, e incluso en CPU.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. La carga recomendada es directa con `safetensors.torch.load_file` en PyTorch o, alternativamente, leyendo los dos escalares desde el propio safetensors en cualquier runtime compatible.
- Latencia y throughput estimados: no disponibles. Al ser una operacion de una multiplicacion y una suma, el tiempo dominante sera el de carga del archivo y el de la llamada, no el computo.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables en la informacion proporcionada; no existen referencias a alternativas de la misma categoria o tamano en los datos de busqueda.

## Limitaciones y advertencias

- El modelo solo representa la funcion f(x) = 3x + 7; cualquier uso fuera de ese rango de comportamiento no esta cubierto por su entrenamiento.
- No es un clasificador tabular pese a la etiqueta `tabular-classification`; quien lo integre esperando un pipeline de clasificacion obtendra una salida escalar continua.
- Riesgo de alucinacion no aplicable al no generar texto, pero si hay riesgo de interpretar erroneamente su salida como una clasificacion o una probabilidad.
- La model card afirma al final "Specify a license before publishing or redistributing this project", lo que contradice la licencia MIT declarada en los metadatos de Hugging Face; conviene verificar la licencia aplicable antes de distribuirlo.
- El recuento de parametros no esta verificado por la plataforma y no se debe inferir a partir de el el tamano de los pesos ni la VRAM requerida.
- El repositorio indica un tamano de 0.0 GB, coherente con dos parametros, lo que refuerza que no contiene otros artefactos relevantes.
- No hay soporte ni documentacion para uso en produccion, entornos multiusuario ni integracion con frameworks de inferencia estandar.
- Los idiomas soportados no estan disponibles porque el modelo no procesa texto.
- Entrada y salida del modelo se describen en float64; si se alimenta con valores float32 en la practica, el error de redondeo esperado cambia y las pruebas de generalizacion reportadas podrian no reproducirse exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/aivora-ai/atom-2
- Archivo de pesos: `atom-2p.1.safetensors` (referenciado en la model card; no se han proporcionado otros enlaces a papers, blogs, repositorios o demos)
