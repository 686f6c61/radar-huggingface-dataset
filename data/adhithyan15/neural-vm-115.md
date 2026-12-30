# adhithyan15/neural-vm-115

## Resumen

`neural-vm-115` es un modelo de regresión afín de una sola entrada y una sola salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: implementa una función lineal escalar `ŷ = 0,375 · x + 0,125` aprendida mediante interfaces del Neural VM de `coding-adventures`, y se distribuye como un checkpoint SafeTensors F64 con dos coeficientes numéricos.

Su propósito documentado es servir como caso de prueba para la suite de estrés «Neural Graph VM» del proyecto `coding-adventures`: entrenamiento supervisado sintético, reproducción determinista del estado del VM y comprobacicón numerica de grafos escalares. Es relevante únicamente como referencia de ingeniería y de verificación numérica, no por sus capacidades predictivas.

El autor advierte explícitamente de que el rendimiento en despliegue y la transferencia a observaciones reales no han sido medidos. El repositorio ocupa 0,0 GB, registra 0 descargas, 0 «likes» y no tiene pipeline de Hugging Face declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (dos coeficientes: peso y sesgo); no es un transformer ni una red neuronal multicapa |
| Parametros totales | 2 coeficientes numéricos (según la model card); el recuento del Hub no está verificado por el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; acepta hasta 64 escalares finitos por script de ejemplo) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 (doble precisión) |
| Idiomas soportados | No disponibles (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de un solo parámetro de escala y un sesgo, con una entrada `x` escalar finita y una salida `ŷ` escalar finita. La ecuación generadora de los datos fue `y = 0,375 · x + 0,125`, y la ecuación aprendida resultó `ŷ = 0,375 · x + 0,12500000000000003`. Los pesos contienen únicamente dos coeficientes numéricos; el ejemplo de Python realiza aritmética escalar directa y la integración con Transformers no ha sido probada.

El entrenamiento se ejecutó con Python 3.12 a través de interfaces públicas del Neural VM: se compiló el grafo escalar de entrenamiento, se crearon el estado de parámetros y del optimizador, y se enviaron las filas ordenadas exactas del dataset con un ID de secuencia fijo y un cursor de muestras basado en cero. Se realizaron 200 actualizaciones con descenso de gradiente estocástico y tasa de aprendizaje 0,08; en cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización. La restauración del checkpoint en el paso 151 y la reproducción de las filas restantes produjeron el mismo estado serializado final del VM. La salida congelada del forward del VM coincidió con el cálculo escalar con un error absoluto inferior a 1e-12.

Sobre 4 entradas sintéticas de validación, el MAE fue de 6,9388939e-18, frente a un MAE de 0,375 del baseline consistente en la media de entrenamiento. El dataset emparejado incluye el calendario de entrenamiento ordenado exacto y las filas de validación separadas; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de los pesos y el hash del checkpoint nativo.

## Capacidades

- Regresión escalar afín de una variable: dado un `x` escalar finito, devuelve `ŷ = 0,375 · x + 0,125`.
- Ejecución por lotes de hasta 64 entradas escalares finitas mediante el script `predict.py`.
- Verificación determinista del estado del VM: restauración de checkpoint y reproducción de pasos con error absoluto menor que 1e-12 frente al cálculo escalar.
- Comprobación numérica de grafos escalares del Neural Graph VM (suite de estrés `coding-adventures`).
- Sin generación de texto, código, matemáticas simbólicas, visión, audio ni capacidades multilingües.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (no es un modelo de lenguaje).

## Casos de uso

- Pruebas de regresión numérica en CI: comparar la predicción del modelo con el cálculo escalar esperado permite detectar desviaciones de precisión en el grafo de entrenamiento e inferencia con tolerancias de 1e-12.
- Validación de determinismo de checkpoints: restaurar el estado en un paso intermedio (por ejemplo, 151) y repetir las filas restantes para comprobar que el estado serializado final coincide bit a bit.
- Verificación de contratos de wrapper: usar el modelo como referencia para comprobar que un wrapper (en Python u otro lenguaje) preserva la semántica numérica, el cursor de muestras y el contrato de checkpoint.
- Sanity check de pipelines de SafeTensors en F64: leer dos coeficientes de doble precisión y comprobar que el cargador no altera la precisión ni el orden de lectura.
- Baseline sintético en experimentos de regresión: servir de suelo trivial (error cuadrático cercano a cero sobre datos generados por la misma función) frente a modelos con aprendizaje no paramétrico.
- Ejercicio didáctico de entrenamiento con SGD: reproducir las 200 actualizaciones con tasa 0,08 y el error cuadrático para ilustrar el ciclo completo de gradientes y actualización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos reportados son de validación propia:

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 6,9388939e-18 |
| MAE del baseline de media de entrenamiento | 0,375 |
| Error absoluto del forward congelado frente a cálculo escalar | < 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, lr = 0,08) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos son F64, por lo que la huella real es del orden de decenas de bytes y la inferencia funciona en CPU.
- GPU recomendadas: no disponibles ni necesarias; el modelo es de dos coeficientes y el ejemplo oficial usa aritmética escalar en Python.
- Cabe en cualquier GPU de consumo, integrada o en CPU sin aceleración; no hay requisito de memoria relevante.
- Opciones de despliegue: ejecución directa con `predict.py` (Python 3.12 y dependencias fijadas en `requirements.txt`); vLLM, llama.cpp, Ollama y TGI no aplican, ya que es un checkpoint SafeTensors F64 sin integración con Transformers.
- Latencia y throughput: no disponibles. El autor indica que el rendimiento en despliegue no ha sido medido.
- Integración con Transformers: no probada según la model card.

## Comparativa con modelos similares

No hay modelos comparables en la información disponible. El modelo no corresponde a ninguna categoría estándar de modelos de lenguaje, visión o audio: es un regresor lineal escalar de dos coeficientes sin familia equivalente publicada en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| neural-vm-115 | 2 coeficientes (F64) | No aplica (no es modelo de secuencia) | MIT | Hugging Face, 0 descargas |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio estrictamente sintético: solo aproxima la función `y = 0,375 · x + 0,125`; no hay evidencia de transferencia a observaciones reales, y el autor declara que no ha sido medida.
- Entrada y salida únicas y escalares: no acepta texto, secuencias ni lotes multidimensionales desde el modelo; el script de ejemplo admite como máximo 64 escalares finitos.
- No es un modelo de lenguaje: no tiene tokenizador, ni vocabulario, ni contexto, ni capacidades multilingües.
- Integración con Transformers no probada; no hay pipeline declarada en el Hub.
- Evaluación de validación muy reducida: solo 4 entradas sintéticas, insuficiente para caracterizar el comportamiento fuera del dominio de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero el modelo extrapola linealmente sin señal de incertidumbre para entradas fuera del rango de entrenamiento.
- Licencia MIT: permisiva para uso comercial, con atribución según el archivo `LICENSE`; el autor pide consultar dicho archivo para la atribución.
- Repositorio con 0 descargas y 0 «likes», sin señales de adopción ni mantenimiento posterior a la creación (2026-12-30).

## Enlaces

- Hugging Face (modelo): https://huggingface.co/adhithyan15/neural-vm-115
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-115/tree/7599dc28ecc559c6155d708baae32302e1b5c3fb
- Código fuente (`coding-adventures`, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Papers, blogs y demos: no disponibles en la información proporcionada.
