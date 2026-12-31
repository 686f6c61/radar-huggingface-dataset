# adhithyan15/neural-vm-149

## Resumen
`neural-vm-149` es un modelo de regresión afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida (`y = 1.125 * x + 1.125`) dentro de la suite de estrés Neural Graph VM del proyecto `coding-adventures`. Su utilidad se limita a comprobaciones de regresión numérica y sintética.

El modelo almacena dos coeficientes en formato F64 SafeTensors y se ejecuta mediante aritmética escalar directa desde Python 3.12. Tras 200 actualizaciones SGD con tasa de aprendizaje 0,05, los coeficientes aprendidos (`ŷ = 1,124999999992516 * x + 1,1249999999746674`) reproducen la ecuación generadora con un error absoluto inferior a 1e-12 en validación.

Su relevancia es exclusivamente de ingeniería: sirve como caso de prueba reproducible (hash de pesos, checkpoint nativo y dataset de entrenamiento emparejado) para validar contratos numéricos y de estado en implementaciones de la Neural VM. No hay integración con Transformers, ni idiomas, ni capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (1 entrada, 1 salida); grafo Neural VM |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); recuento oficial no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada escalar, hasta 64 valores por invocación en el script de ejemplo) |
| Tipos de cuantizacion | No disponible; pesos en F64 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64, 2 coeficientes) |

## Arquitectura y entrenamiento
La arquitectura es un regresor lineal de una variable: `ŷ = weight * x + bias`, compilado como grafo escalar en la Neural VM y ejecutado con aritmética de precisión doble. El script `predict.py` lee los SafeTensors F64, acepta hasta 64 entradas escalares finitas y devuelve el ID del modelo junto con las predicciones en JSON; la integración con Transformers no está probada.

El entrenamiento se realizó en Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo, creación del estado de parámetros y optimizador, y envío de las filas ordenadas del dataset con un cursor de muestra base cero. Cada paso calculó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; 200 actualizaciones con lr 0,05. Restaurar el checkpoint en el paso 114 y reproducir las filas restantes replicó el estado serializado final. La salida del forward congelado coincidió con el cálculo escalar dentro de 1e-12 de error absoluto. En 4 entradas de validación sintética, el MAE fue 2,53325971e-11, frente a 1,125 del baseline de media constante.

## Capacidades
- Regresión escalar univariante: estima `ŷ` a partir de un `x` finito.
- Comprobaciones de regresión numérica y sintética en la suite Neural Graph VM.
- Reproducibilidad determinista: restaurar un checkpoint y reproducir el orden de muestras regenera exactamente el estado.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso
- Validación de contratos numéricos: usar el modelo como oráculo de precisión para verificar que una implementación de la Neural VM reproduce el forward escalar dentro de 1e-12.
- Pruebas de regresión en CI: ejecutar `predict.py` sobre las 4 filas de validación para detectar derivas en precisión o en el formato SafeTensors.
- Verificación de checkpoints: guardar y restaurar el estado en un paso intermedio (por ejemplo, 114) y comprobar que el estado final serializado coincide.
- Evaluación de wrappers en otros lenguajes: cualquier wrapper que exponga APIs equivalentes de grafo, entrenamiento y estado puede compararse contra las ejecuciones Python 3.12 documentadas.
- Calibración de pipelines de entrenamiento sintético: comprobar que el manejo del cursor de muestra y la acumulación de gradientes SGD producen los coeficientes esperados.
- Benchmark de precisión F64: medir la fidelidad numérica de lectores SafeTensors y operaciones de punto flotante en doble precisión en distintas plataformas.

## Benchmarks y rendimiento
Datos de validación disponibles en la model card:

| Metrica | Resultado |
|---|---|
| MAE en 4 entradas de validacion sintetica | 2,53325971e-11 |
| MAE del baseline de media constante | 1,125 |
| Error absoluto del forward congelado frente a calculo escalar | < 1e-12 |
| Ecuacion generadora | y = 1,125 * x + 1,125 |
| Ecuacion aprendida | ŷ = 1,124999999992516 * x + 1,1249999999746674 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) porque no aplican a este modelo. El rendimiento de despliegue y la transferencia a observaciones reales están sin medir.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo consta de dos coeficientes F64 y se ejecuta con aritmética escalar, por lo que cabe en cualquier CPU o GPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: script Python 3.12 con `predict.py` y las dependencias fijadas en `requirements.txt`; no hay soporte probado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por invocación es de aritmética escalar O(1) por entrada (hasta 64 entradas por ejecución en el script de ejemplo).

## Comparativa con modelos similares
No disponible. No se conocen modelos comparables publicados en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado: solo implementa una función afín sintética; no es un modelo de lenguaje ni de propósito general.
- Rendimiento de despliegue y transferencia a datos reales sin medir, según declara el autor.
- Entradas restringidas a valores numéricos escalares finitos, máximo 64 por invocación en el script de ejemplo.
- Repositorio de tamaño 0,0 GB y sin descargas ni "likes"; recuento de parámetros sin verificar oficialmente. No debe inferirse tamaño de pesos ni VRAM a partir de él.
- Integración con Transformers no probada.
- Licencia MIT: permisiva para uso comercial, condicionada a la conservación del aviso de copyright y atribución del proyecto `coding-adventures`.
- Sesgos conocidos: no disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-149
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-149/tree/41fd8e9ee54fc0485c5d79a2c1ce6d6a4ba401ae
- Repositorio fuente (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Repositorio fuente (raíz): https://github.com/adhithyan15/coding-adventures
