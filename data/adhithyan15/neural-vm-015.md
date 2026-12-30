# adhithyan15/neural-vm-015

## Resumen

`neural-vm-015` es un regresor afín de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda en el sentido habitual: aproxima una función sintética conocida (`y = -2.125 * x + 0.125`) mediante dos coeficientes numéricos entrenados con el framework Neural VM del proyecto `coding-adventures`. Su propósito es servir como prueba de estrés de regresión sintética y verificación numérica dentro de una suite de validación.

El artefacto se distribuye en formato SafeTensors (F64) y contiene únicamente dos coeficientes escalares (`weight` y `bias`). La ecuación aprendida (`ŷ = -2.125 * x + 0.12499999999999996`) reproduce la función generadora con error absoluto inferior a 1e-12, lo que lo convierte en un caso de referencia controlado más que en un modelo desplegable en producción.

Su relevancia es metodológica: documenta de forma reproducible un flujo de entrenamiento completo (compilación del grafo escalar, estado del optimizador, cursor de muestras y checkpoint) y permite contrastar implementaciones de Neural VM entre lenguajes. El propio autor advierte de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afin escalar (1 entrada, 1 salida); grafo Neural VM |
| Parametros totales | 2 coeficientes numericos (weight y bias); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no procesa texto; admite hasta 64 entradas escalares finitas) |
| Tipos de cuantizacion | No disponible; pesos en F64 |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor lineal de un único escalar: `ŷ = weight * x + bias`. El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se inicializaron parámetros y estado del optimizador y se enviaron las filas de entrenamiento en el orden exacto del dataset, con un `sequence ID` fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD.

Se realizaron 200 actualizaciones con tasa de aprendizaje 0.08. La reproducibilidad del estado serializado se verificó restaurando el checkpoint en el paso 50 y repitiendo las filas restantes, obteniendo el mismo estado final de la VM. La salida de la pasada congelada de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue 0, frente a un MAE de 2.125 para la línea base que predice la media constante del conjunto de entrenamiento. Los wrappers en otros lenguajes distintos de Python 3.12 quedaron fuera de la evaluación.

## Capacidades

- Regresión numérica escalar de una entrada y una salida sobre valores finitos.
- Aproximación exacta de una función afín sintética conocida, con error menor que 1e-12.
- Procesamiento por lotes de hasta 64 entradas escalares finitas en el script de ejemplo.
- Verificación de contratos numéricos, de cursor de muestras y de checkpoint en Neural VM.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.

## Casos de uso

- Prueba de estrés de regresión sintética: se usa como caso controlado con solución analítica conocida (`y = -2.125 * x + 0.125`) para comprobar que el pipeline de entrenamiento converge con MAE 0.
- Validación de implementaciones de Neural VM: permite comparar wrappers de distintos lenguajes replicando el orden exacto de filas, el optimizador SGD (200 pasos, lr 0.08) y el checkpoint del paso 50.
- Verificación de reproducibilidad de checkpoints: el estado serializado puede restaurarse y repetirse la secuencia de entrenamiento para comprobar que el estado final coincide bit a bit.
- Test de integración de lectura de SafeTensors en F64: el artefacto sirve para validar cargadores que lean dos tensores escalares y comprueben precisión de doble precisión.
- Comprobación de precisión numérica: se emplea para medir que la pasada congelada de la VM coincide con la aritmética escalar dentro de 1e-12.
- Pruebas de regresión en CI: un test automatizado puede ejecutar `predict.py` con entradas fijas (por ejemplo -1.5, 0.5, 1.5) y verificar las predicciones esperadas frente a la ecuación de referencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en validacion (4 entradas sinteticas) | 0 |
| MAE linea base (media constante del entrenamiento) | 2.125 |
| Error absoluto pasada congelada VM vs calculo escalar | < 1e-12 |
| Ecuacion generadora | y = -2.125 * x + 0.125 |
| Ecuacion aprendida | ŷ = -2.125 * x + 0.12499999999999996 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; los pesos son dos coeficientes F64 y el repositorio ocupa 0.0 GB.
- GPU recomendadas: no aplica; la inferencia es aritmética escalar y puede ejecutarse en CPU en Python 3.12 con las dependencias fijadas.
- Cabe en cualquier GPU consumer o incluso sin GPU.
- Opciones de despliegue: script `predict.py` con Python 3.12 (`python -I -B predict.py -1.5 0.5 1.5`). La integración con Transformers está sin probar. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido. El autor indica explícitamente que el rendimiento en despliegue no se ha evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-015 | 2 coeficientes F64 | No aplica (hasta 64 escalares) | MAE 0 en validacion sintetica | MIT | Hugging Face (0 descargas) |
| Regresor lineal OLS manual | 2 coeficientes | No aplica | No medido | Segun implementacion | Generico |
| Otros modelos de la suite Neural VM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas directas publicadas en la informacion proporcionada; los regresores lineales convencionales son funcionalmente equivalentes pero no comparten contrato de VM ni dataset pareado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no genera idioma ni responde instrucciones.
- Solo admite entradas escalares finitas; el ejemplo procesa como máximo 64 valores.
- El rendimiento en despliegue real y la transferencia a observaciones no sintéticas no se han medido, según el propio autor.
- La predicción depende de una única característica; no captura relaciones no lineales ni multivariables.
- El recuento de parámetros de la plataforma no está verificado, y el tamaño del repo es 0.0 GB.
- Riesgo de alucinación no aplica al no generar texto; los riesgos son de precisión numérica y de saturación con valores no finitos.
- Sesgos conocidos: no disponible.
- Integración con Transformers no probada; fuera de scope cualquier uso fuera del script de ejemplo.
- Licencia MIT: permite uso comercial y modificación con atribución; requiere conservar el aviso de copyright y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-015
- Dataset pareado: https://huggingface.co/datasets/adhithyan15/neural-vm-015/tree/3b5ebd562d2d8688d5823cdbb44a63bf587ea2ae
- Codigo fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
