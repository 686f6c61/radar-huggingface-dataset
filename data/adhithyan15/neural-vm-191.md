# adhithyan15/neural-vm-191

## Resumen

neural-vm-191 es un modelo de regresion afín sintetica desarrollado por adhithyan15 dentro del proyecto `coding-adventures`. No es un modelo de lenguaje: es un regresor de una entrada y una salida que aproxima una funcion objetivo sintetica conocida (`y = 2.375 * x - 0.875`) y devuelve un escalar estimado `ŷ`. Su proposito es servir como caso de control en la suite de pruebas Neural Graph VM, no como herramienta de proposito general.

Los pesos contienen unicamente dos coeficientes numericos (peso y sesgo) almacenados en formato SafeTensors F64. El entrenamiento se realizo mediante interfaces publicas del Neural VM, con 200 actualizaciones SGD y tasa de aprendizaje 0.08, sin usar Transformers ni infraestructura de modelos de lenguaje. El modelo reaprende la ecuacion con precision de doble precision (MAE de 5.55e-17 sobre cuatro entradas de validacion sintetica).

Su relevancia es acotada: sirve para validar la reproduccion determinista de un flujo de entrenamiento (checkpoint en el paso 90, rejuego de filas y coincidencia del estado serializado) y para pruebas de regresion numerica dentro del proyecto. La model card declara explicitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor lineal afín (una entrada, una salida) sobre Neural VM; no es un transformer |
| Parametros totales | 2 coeficientes numericos (peso y sesgo); recuento sin verificar en Hugging Face |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no gestiona texto) |
| Tipos de cuantizacion | No disponible; pesos en F64 (doble precision) |
| Idiomas soportados | No disponibles (entrada numerica escalar, no texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor lineal afín de la forma `ŷ = w * x + b`, implementado sobre la abstraccion Neural VM del proyecto `coding-adventures`. El grafo escalar de entrenamiento compila los parametros y el estado del optimizador y procesa filas ordenadas exactas del dataset con un ID de secuencia fijo y un cursor de muestra basado en cero. Cada paso evalua la prediccion previa a la actualizacion y el error cuadratico, acumula gradientes y aplica una actualizacion SGD.

El entrenamiento uso 200 actualizaciones con tasa de aprendizaje 0.08 en Python 3.12. La reproducibilidad se verifico restaurando el checkpoint del paso 90 y reejecutando las filas restantes: el estado serializado final coincide. La salida del forward congelado de la VM coincide con el calculo escalar dentro de 1e-12 de error absoluto. No hay RLHF, DPO ni datos de texto; el dataset es sintetico y esta emparejado en el repositorio de datasets. Sobre 4 entradas de validacion sintetica, el MAE fue 5.55111512e-17, frente a un MAE de 2.375 de la linea base de media constante.

## Capacidades

- Regresion numerica escalar de una entrada y una salida sobre la funcion afín sintetica `y = 2.375 * x - 0.875`.
- Prediccion determinista con precision F64; tolerancia verificada de 1e-12 frente al calculo escalar.
- Acepta hasta 64 entradas escalares finitas por invocacion desde el script de ejemplo `predict.py`.
- Reproduccion de checkpoint y rejuego exacto de filas de entrenamiento (contrato de cursor de muestra y estado serializado).
- No soporta generacion de texto, razonamiento, codigo, matematicas generales, vision, audio, tool calling, agentes ni capacidades multilingues.
- Integracion con Transformers no probada segun la model card.

## Casos de uso

- Prueba de regresion numerica en la suite Neural Graph VM: el modelo sirve como oraculo de referencia para comprobar que el forward del VM reproduce el calculo escalar dentro de 1e-12.
- Validacion de reproducibilidad de entrenamiento: permite rejugar las filas desde el checkpoint del paso 90 y confirmar que el estado serializado final coincide con el original.
- Test de determinismo de la serializacion SafeTensors F64: dos coeficientes conocidos facilitan comprobar que la carga/escritura de pesos no introduce deriva numerica.
- Benchmark de baseline frente a la media constante: el MAE de 5.55e-17 frente a 2.375 sirve para calibrar metricas en pipelines sinteticos.
- Integracion continua del proyecto `coding-adventures`: `python -I -B predict.py` con entradas finitas encaja como paso de CI que valida la API de prediccion.
- Material de ejemplo educativo: ilustra el ciclo completo compilar grafo, crear estado, entrenar con SGD, guardar checkpoint y recargar en un framework propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los unicos datos numericos reportados son sinteticos y propios del proyecto:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas de validacion sintetica | 5.55111512e-17 |
| MAE de la linea base de media constante | 2.375 |
| Diferencia forward VM frente a calculo escalar | < 1e-12 (error absoluto) |
| Ecuacion generadora | y = 2.375 * x + (-0.875) |
| Ecuacion aprendida | ŷ = 2.375 * x + (-0.8749999999999998) |

## Requisitos de hardware

- VRAM estimada: practicamente nula; dos coeficientes en F64 ocupan unos 16 bytes. El tamano del repo en Hugging Face es 0.0 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. El ejemplo usa Python 3.12 con `predict.py`.
- Cabe en cualquier consumer GPU o incluso en CPU/microcontrolador, dado el coste computacional de una operacion afín.
- Opciones de despliegue: script Python `predict.py` con SafeTensors F64. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles formalmente; en la practica, la prediccion se resuelve en microsegundos por entrada al ser aritmetica escalar directa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neural-vm-191 | Regresor lineal afín sintetico | 2 coeficientes | No aplica | MAE 5.55e-17 en validacion sintetica | MIT | Hugging Face |
| Linea base de media constante | Baseline estadistico | 1 media | No aplica | MAE 2.375 | No disponible | No es modelo |
| Otros modelos de la suite Neural VM del proyecto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables publicados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito unico: solo aproxima la funcion afín `y = 2.375 * x - 0.875`; cualquier otra tarea queda fuera de su dominio.
- La model card declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido; los resultados reportados son exclusivamente sobre datos sinteticos.
- No soporta texto ni idiomas; las entradas deben ser escalares numericos finitos (hasta 64 por invocacion).
- La integracion con Transformers no ha sido probada; el uso depende del script Python y del proyecto `coding-adventures` a una revision concreta.
- El recuento de parametros en Hugging Face figura sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de ese dato.
- Licencia MIT permite uso comercial con atribucion; consultar `LICENSE` en el repositorio para los terminos exactos.
- Riesgo de alucinacion no aplicable al no generar texto; el riesgo relevante es la extrapolacion fuera del rango de valores finitos admitidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-191
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-191/tree/3b31fd36c47a277ada9ac797087375f6cd84d68b
- Repositorio fuente `coding-adventures` (revision 75d5b596e): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
