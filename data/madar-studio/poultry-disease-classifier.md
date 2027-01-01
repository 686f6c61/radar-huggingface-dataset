# madar-studio/poultry-disease-classifier

## Resumen
El modelo `madar-studio/poultry-disease-classifier` es una red neuronal convolucional pequena entrenada desde cero para clasificar una fotografia de un ave entre tres enfermedades: coccidiosis, viruela aviar (*fowlpox*) y enfermedad de Newcastle. Lo desarrolla Madar Studio como proyecto de demostracion educativa, con inferencia en el navegador y sin pretemporada ni APIs externas.

Con solo 79.475 parametros y una entrada de 96x96 RGB, el modelo resuelve un problema de clasificacion multiclase (3 salidas) sobre un conjunto de datos diminuto (407 imagenes del dataset `Evet-Africa/poultry-disease-dataset`). Su relevancia no reside en el rendimiento absoluto —71,9 % de exactitud en el conjunto de prueba—, sino en mostrar un flujo completo y reproducible: entrenamiento en CPU, evaluacion honesta con metricas por clase y despliegue en el navegador mediante JavaScript plano.

El modelo no incluye clase "sana", no es una herramienta de diagnostico y su licencia AGPL-3.0, heredada del dataset, impide su uso en productos propietarios cerrados. Es util como material docente y como punto de partida para estudiar fallos tipicos (sobreajuste al fondo de camara, ausencia de clases negativas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (4 bloques Conv2d-BatchNorm-ReLU-MaxPool, GAP, dropout 0,25, capa linear a 3 clases) |
| Parametros totales | 79.475 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada fija de 96x96 RGB) |
| Tipos de cuantizacion | No disponible (pesos float32 en `model.json`, base64 por tensor) |
| Idiomas soportados | Interfaces de demo en ingles, arabe, neerlandes y aleman; el modelo en si no procesa texto |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model.json` (float32 en base64 por tensor) y `metrics.json` |
| Entrada | Imagen RGB 96x96 normalizada con media/desviacion de ImageNet |
| Clases | Coccidiosis, fowlpox, Newcastle |
| Biblioteca | PyTorch (entrenamiento); inferencia en JavaScript para las demos |

## Arquitectura y entrenamiento
La red tiene cuatro bloques secuenciales `Conv2d(kernel 3x3, padding=1, bias=False) -> BatchNorm2d -> ReLU -> MaxPool2d(2)` con anchuras de canal 16, 32, 64 y 96. Tras ellos aplica *global average pooling*, un dropout de 0,25 y una capa lineal final de 3 salidas. La entrada es una imagen RGB de 96x96 normalizada con media y desviacion estandar de ImageNet. El modelo se entreno desde cero, sin pesos preentrenados y en CPU.

El entrenamiento se realizo sobre el dataset `Evet-Africa/poultry-disease-dataset` (407 imagenes: 157 de fowlpox, 134 de coccidiosis y 116 de Newcastle), dividido de forma estratificada 70/15/15 con semilla fija 42 (283 entrenamiento, 60 validacion y 64 prueba). Se ejecutaron 45 epocas con lotes de 32, optimizador AdamW (lr 3e-3, *weight decay* 1e-4), planificador OneCycle y suavizado de etiquetas de 0,05. Las tecnicas de aumento de datos incluyeron recorte redimensionado aleatorio (0,65-1,0), volteo horizontal y perturbaciones de brillo, contraste y saturacion. El checkpoint publicado corresponde a la mejor epoca de validacion de una unica ejecucion.

## Capacidades
- Clasificacion de imagenes de aves en tres condiciones: coccidiosis, fowlpox y enfermedad de Newcastle.
- Salida de probabilidades por clase (distribucion de 3 valores) a partir de una imagen RGB de 96x96.
- Inferencia local en el navegador con JavaScript plano, sin servidor ni API externa.
- Demos publicas en ingles, arabe, neerlandes y aleman.
- No soporta *tool calling*, agentes, razonamiento multietapa ni conversacion de texto: es un clasificador de imagenes puro.
- No dispone de clase "sana" ni de mecanismo fiable de rechazo fuera de dominio (ver limitaciones).

## Casos de uso
- Demostracion educativa de un pipeline completo de vision por computador: permite mostrar desde cero el ciclo de entrenar, evaluar y desplegar un clasificador en el navegador; la pequena escala (79.475 parametros) hace que sea inspeccionable y entendible en una clase o taller.
- Ensayos sobre deteccion de fallos en modelos agricolas de baja escala: sirve como caso de estudio para analizar sobreajuste al fondo de camera, confusiones entre clases (Newcastle-coccidiosis) y falta de clase negativa.
- Referencia para proyectos de campo en concreto, con poca huella computacional: al ejecutarse en CPU o en el navegador del usuario, no requiere servidor ni conexion una vez cargada la pagina; util en entornos con conectividad intermitente.
- Prototipado de interfaz multilingue (ingles, arabe, neerlandes y aleman): el codigo de las demos muestra como servir la misma etiqueta en varios idiomas para usuarios de distintas regiones.
- Validacion de metodologia de evaluacion: los ficheros `metrics.json` y la matriz de confusion permiten documentar y comparar tecnicas de reporte honesto (por clase, con conjunto de prueba independiente).
- Punto de partida para reentrenamiento con datos propios: el script de arquitectura simple y la licencia AGPL permiten adaptar el modelo a nuevas clases si se dispone de un conjunto etiquetado bajo la misma licencia abierta.

## Benchmarks y rendimiento

Metricas sobre el conjunto de prueba retenido (64 imagenes, 15 % del total):

| Metrica | Valor |
|---|---|
| Exactitud en validacion (15 %) | 78,3 % |
| Exactitud en prueba retenida (15 %) | 71,9 % (46/64) |
| Confianza media en prueba | 65,3 % |

Desglose por clase:

| Clase | n | Precision | Recall | F1 |
|---|---|---|---|---|
| Coccidiosis | 21 | 0,69 | 0,86 | 0,77 |
| Fowlpox | 25 | 0,89 | 0,64 | 0,74 |
| Newcastle | 18 | 0,60 | 0,67 | 0,63 |

Matriz de confusion (filas = verdad, columnas = prediccion; orden coccidiosis / fowlpox / Newcastle):

```
[[18,  0,  3],
 [ 4, 16,  5],
 [ 4,  2, 12]]
```

Comprobacion fuera de dominio: sobre 24 imagenes no relacionadas (paisajes y objetos aleatorios), solo 10 obtuvieron una confianza inferior al 60 %, por lo que la advertencia por baja confianza no es un detector fiable de imagenes fuera de dominio. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 MB para los pesos en float32 (79.475 parametros), mas el overhead del runtime (unos 10-20 MB cargando PyTorch). En navegador, la memoria depende del entorno JavaScript pero es tambien minima.
- GPU recomendadas: ninguna en particular; el modelo funciona en CPU sin problema, dado su tamano.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo, aunque es superfluo acelerarlo.
- Opciones de despliegue: inferencia en navegador con JavaScript plano (demos oficiales); PyTorch para inferencia local; exportacion a ONNX no esta documentada pero es trivial por la simplicidad de la arquitectura.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano y la entrada 96x96, la inferencia en CPU o en navegador debe situarse en el orden de milisegundos a decenas de milisegundos, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `madar-studio/poultry-disease-classifier` | 79.475 | 96x96 RGB | 3 | AGPL-3.0 | Hugging Face |
| Otros clasificadores veterinarios de similares caracteristicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables publicados en la informacion proporcionada; la ficha se limita, por tanto, a este unico modelo.

## Limitaciones y advertencias
- No es una herramienta diagnostica: la salida indica "esta foto se parece mas a", no "este ave tiene". Un veterinario es quien diagnostica.
- No existe clase "sana": cualquier imagen, incluida una de un ave sana, devolvera una de las tres condiciones. Un valor bajo debe interpretarse como ausencia de respuesta, no como "sana".
- Unica fuente de datos: 407 imagenes de un solo conjunto. Es posible que el modelo haya aprendido el fondo de camara en lugar de la lesion; no se ha realizado prueba con datos de fuentes cruzadas.
- No cubre imagenes post mortem ni de tejidos internos: solo ve lo que aparece en el encuadre.
- Newcastle es la clase con peor rendimiento (F1 0,63) y la mas confundida con coccidiosis.
- El umbral de baja confianza atrapa menos de la mitad de imagenes fuera de dominio (10 de 24 por debajo del 60 %), por lo que no sirve como detector fiable de "esto no es de mi dominio".
- Sesgos conocidos: no disponibles de forma explicita mas alla del sesgo derivado de un unico dataset.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si el riesgo de clasificar erroneamente cualquier imagen con confianza no trivial.
- Licencia AGPL-3.0 heredada del dataset: impide su uso en productos propietarios cerrados; si se construye sobre el modelo, debe mantenerse derivado abierto y acreditar a los autores del dataset.
- Uso previsto: demostracion y educacion. No apto para decisiones clinicas ni comerciales, ni para triaje.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/madar-studio/poultry-disease-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Evet-Africa/poultry-disease-dataset
- Demo en arabe: https://madar-poultry-vision.pages.dev/ar/
- Demo en ingles: https://madar-poultry-vision.pages.dev/en/
- Demo en neerlandes: https://madar-poultry-vision.pages.dev/nl/
- Demo en aleman: https://madar-poultry-vision.pages.dev/de/
- Escribo del desarrollo (arabe): https://madar-poultry-vision.pages.dev/writeup.html
- Sitio de Madar Studio: https://madar-studio-65m.pages.dev
