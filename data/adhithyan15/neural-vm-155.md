# adhithyan15/neural-vm-155

## Resumen
neural-vm-155 es un modelo de regresion afin de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una funcion objetivo sintetica conocida, `y = 1.375 * x + 0.125`, dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Recibe un escalar numerico finito `x` y devuelve una estimacion escalar finita `ŷ`.

El modelo se ha entrenado con 200 actualizaciones SGD (learning rate 0.08) sobre las filas ordenadas de un dataset sintetico y se distribuye en formato SafeTensors con dos coeficientes numericos. Su relevancia es acotada: sirve como verificacion reproducible de las interfaces de entrenamiento, estado y checkpoint de Neural VM, no como componente para cargas reales.

La transferencia a observaciones reales y el rendimiento en despliegue no se han medido, segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor lineal afin escalar (no transformer); un input, un output |
| Parametros totales | Dos coeficientes numericos (peso y sesgo); recuento de parametros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta 64 escalares finitos por llamada en el script de ejemplo) |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponible (no aplica: modelo numerico) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un modelo afin escalar sin capas ocultas: `ŷ = weight * x + bias`. Los pesos serializados contienen exactamente dos coeficientes numericos en precision F64, con valor aprendido `weight = 1.375` y `bias = 0.12499999999999996`, frente a la ecuacion generadora `y = 1.375 * x + 0.125`.

El entrenamiento se ejecuto con Python 3.12 sobre las interfaces publicas de Neural VM: se compilo el grafo de entrenamiento escalar, se crearon el estado de parametros y del optimizador, y se enviaron las filas ordenadas exactas del dataset con un ID de secuencia fijo y un cursor de muestras basado en cero. En cada paso se evaluaba la prediccion previa a la actualizacion y el error cuadratico, se acumulaban gradientes y se aplicaba una actualizacion SGD. Se realizaron 200 actualizaciones con learning rate 0.08. La restauracion del checkpoint en el paso 93 y la reproduccion de las filas restantes reprodujo el estado final serializado de la VM. La salida forward congelada de la VM coincidio con el calculo escalar con un error absoluto inferior a 1e-12. No se emplearon RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Regresion sintetica escalar: aproxima la funcion afin `y = 1.375 * x + 0.125` para entradas numericas finitas.
- Evaluacion de hasta 64 entradas escalares finitas por invocacion mediante el script `predict.py`, que devuelve el ID del modelo y predicciones JSON.
- Comprobacion numerica: el script usa aritmetica escalar directa y lee pesos F64 SafeTensors.
- Verificacion de contratos de entrenamiento y checkpoint de Neural VM (replay determinista, cursor de muestras, hash de pesos y hash del checkpoint nativo).
- No soporta generacion de texto, razonamiento, codigo, matematicas simbolicas, vision, audio, tool calling, agentes ni capacidades multilingues.
- La integracion con Transformers no esta probada, segun la model card.

## Casos de uso
- Pruebas de regresion numerica de la suite Neural Graph VM: se usa como caso de referencia con solucion analitica conocida para detectar desviaciones en el grafo de entrenamiento o en la serializacion de pesos.
- Validacion de wrappers de Neural VM en otros lenguajes: permite comprobar que una implementacion alternativa respeta el contrato de cursor de muestras y de checkpoint, replicando el estado final serializado.
- Verificacion de pipelines de checkpoint y replay: restaurar el paso 93 y reejecutar las filas restantes debe reproducir el estado final; util como test de integracion en CI.
- Comprobacion de precision en F64: comparar la salida forward congelada frente al calculo escalar con tolerancia de 1e-12 para detectar perdidas de precision en la carga de SafeTensors.
- Calibracion de utilidades de evaluacion: con MAE 0 en las 4 entradas de validacion frente a MAE 1.375 del baseline de media constante, sirve para validar metricas de error en herramientas internas de evaluacion.
- Documentacion y formacion interna: ejemplo minimo reproducible de un ciclo completo de entrenamiento SGD (200 pasos, lr 0.08) sobre una VM de grafos.

## Benchmarks y rendimiento
Datos de validacion publicados en la model card (4 entradas sinteticas):

| Metrica | neural-vm-155 | Baseline media constante |
|---|---|---|
| MAE en validacion | 0 | 1.375 |
| Error absoluto maximo forward frente a calculo escalar | < 1e-12 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y los pesos son dos coeficientes F64 (16 bytes), por lo que la huella es despreciable.
- GPU recomendadas: no aplica; la inferencia es aritmetica escalar en CPU.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido metricas de despliegue.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (regresores sinteticos de una entrada y una salida).

## Limitaciones y advertencias
- Sesgos conocidos: no evaluados; al tratarse de un ajuste a una funcion afin sintetica, no hay datos de sesgo.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo solo es valido dentro del dominio de la funcion sintetica; fuera de el no hay garantia de precision.
- El rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- Solo se ha ejercitado Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluacion.
- Entradas limitadas a escalares numericos finitos; el ejemplo admite como maximo 64 por invocacion.
- La integracion con Transformers no esta probada.
- Licencia MIT: permite uso comercial con atribucion segun el archivo `LICENSE` del repositorio.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-155
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-155/tree/3c8caf27a730b75e743edd59ac3c36a459462ffa
- Codigo fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
