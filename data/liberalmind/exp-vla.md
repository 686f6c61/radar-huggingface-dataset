# LiberalMind/exp-vla

## Resumen

ECHO Joint Head es un pequeño controlador numérico entrenado por LiberalMind para la escena del telescopio de la planta superior en ECHO Villa, un entorno de simulación robótica. El modelo recibe una pose inicial ya dentro del alcance, un objetivo geométrico expresado en el marco del robot simulado y una elevación objetivo del telescopio, y predice cinco consignas absolutas de articulación del brazo izquierdo en radianes. No es un checkpoint de Gemma, ni una política completa del robot, ni un modelo de cámara a profundidad, ni un controlador de hardware.

Se trata de un fixture de investigación muy acotado: un head de regresión ridge polinómica ajustado sobre muestras factibles de cinemática inversa numérica generadas en simulador. La relevancia radica en su papel dentro de una demo híbrida donde un Gemma 4 E2B BF16 sin modificar elige un incremento de elevación a partir de una imagen y este checkpoint imita las salidas articulares del controlador determinista de simulación. El interés práctico es metodológico (imitation learning sobre un profesor geométrico exacto) más que de despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Head de regresion ridge polinomica sobre caracteristicas geometricas (no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada estructurada, no secuencial) |
| Tipos de cuantizacion | no disponible (no requiere GPU ni pesos de gran tamano) |
| Idiomas soportados | no disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | JSON / ficheros de modelo (`model.json`, `metrics.json`, `infer.py`) |

## Arquitectura y entrenamiento

El modelo es un head de regresión ridge polinómica ajustado únicamente sobre muestras factibles del profesor. El profesor es un controlador de cinemática inversa numérica que utiliza posiciones exactas del simulador. La entrada son la pose inicial, el objetivo geométrico en el marco del robot simulado y la elevación objetivo del telescopio; la salida son cinco consignas absolutas de articulación del brazo izquierdo en radianes. No hay transformer, ni atención, ni compresión de contexto: es un ajuste supervisado clásico sobre características geométricas.

El conjunto de datos consta de 144 episodios simulados con colocación de base, elevación inicial y dirección/magnitud de movimiento aleatorizadas: 96 de entrenamiento, 24 de validación y 24 de test reservado. La distribución de colocación de la base en test está desplazada respecto a la de entrenamiento, todos en la misma escena. La evaluación en navegador sobre el test reservado usó los 24 episodios completos, sin que ninguno se empleara para ajuste ni selección de hiperparámetros. No se reporta uso de RLHF, DPO ni datos reales de robot.

## Capacidades

- Predicción de cinco consignas absolutas de articulación del brazo izquierdo en radianes a partir de pose inicial, objetivo geométrico y elevación objetivo.
- Imitación de un controlador de cinemática inversa numérica en la escena del telescopio de ECHO Villa.
- Funcionamiento sin GPU, sin pesos de Gemma y sin paquetes de Python adicionales para el head numérico.
- Integración como etapa numérica dentro de una demo híbrida donde un VLM elige el incremento de elevación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es una política para el robot completo ni un controlador de hardware.

## Casos de uso

- Evaluación de imitación de profesor geométrico: usar el head como referencia para medir cuánto se acerca un aprendiz a las salidas de cinemática inversa exacta, con 0,448° de error absoluto medio frente a 2,702° de mantener la pose inicial.
- Fixture de investigación en simulación: reproducir la escena del telescopio de ECHO Villa con el rig de simulador correspondiente para comparar variantes de head o de características.
- Validación de pipelines híbridos VLM más controlador numérico: el head actúa como etapa determinista tras la elección de elevación de Gemma 4 E2B BF16, permitiendo aislar el error del componente numérico.
- Docencia y demostraciones de imitation learning: ejemplo mínimo de ajuste ridge sobre muestras factibles de un profesor de cinemática inversa, ejecutable con `infer.py --input example.json`.
- Pruebas de robustez a cambio de distribución: el test reservado con colocación de base desplazada respecto a entrenamiento sirve para estudiar generalización geométrica acotada.
- Verificación de tolerancias geométricas en navegador: comprobar que las predicciones mantienen el objetivo dentro de 15 mm en los ocho pasos de la demo (24/24 episodios; 22/24 dentro de 10 mm).
- Referencia negativa: documentar qué no debe esperarse de un head de este tipo (no aborda el objetivo desde pose arbitraria, no gestiona colisiones ni pérdida de sensores).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error absoluto medio de articulación (objetivos factibles del profesor, test reservado) | 0,448° |
| Error absoluto medio manteniendo ángulos iniciales | 2,702° |
| Episodios dentro de 15 mm del objetivo geométrico en los ocho pasos | 24/24 |
| Episodios dentro de 10 mm | 22/24 |
| Distancia geométrica mediana (192 pasos medidos) | 1,01 mm |
| Distancia geométrica p95 | 8,58 mm |
| Distancia geométrica máxima | 14,65 mm |

Estas cifras son distancias geométricas en simulador, no precisión física ni tasas de éxito en habitaciones reales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el head numérico no requiere GPU.
- GPU recomendadas: no aplica para el head; la demo híbrida completa depende del VLM Gemma 4 E2B BF16 si se ejecuta con el componente visual.
- Cabe en cualquier CPU consumer, sin GPU dedicada, para el head numérico.
- Opciones de despliegue: ejecución directa con `python infer.py --input example.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables de la misma categoría (heads numéricos de imitación para escenas robóticas simuladas) en la información disponible.

## Limitaciones y advertencias

- No es un checkpoint de Gemma ni una política para el robot completo; su uso fuera del rig de simulador correspondiente no está soportado.
- No aborda el objetivo desde una pose arbitraria: requiere una pose inicial ya dentro del alcance.
- No gestiona colisiones, pérdida de sensores ni dinámica de contacto o agarre.
- La evaluación en navegador es geométrica, no una benchmark end-to-end con cámara en vivo ni una tasa de éxito física en habitaciones reales.
- Entrenado y evaluado en una única escena (telescopio de ECHO Villa); la generalización a otras escenas o configuraciones no está demostrada.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: el modelo no procesa lenguaje.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones fuera de rango fuera de la distribución de entrenamiento.
- El test reservado tiene la distribución de colocación de base desplazada respecto a entrenamiento, lo que acota la confianza en generalización geométrica.

## Enlaces

- Hugging Face: https://huggingface.co/LiberalMind/exp-vla
- Demo ECHO Villa: https://liberalmind.space/echo-demo/
- Laboratorio de control híbrido y entrada exacta del modelo: https://liberalmind.space/echo-control-lab/
