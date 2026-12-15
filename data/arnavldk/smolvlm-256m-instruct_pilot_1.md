# Arnavldk/SmolVLM-256M-Instruct_Pilot_1

## Resumen

SmolVLM-256M-Instruct_Pilot_1 es un ajuste fino completo de SmolVLM-256M-Instruct (HuggingFaceTB) publicado por el usuario Arnavldk. El modelo actúa como política de piloto automático para aterrizar un Cessna 172 SP simulado en X-Plane 12: recibe una imagen de cabina, lecturas públicas de instrumentos y el historial reciente de controles, y propone una llamada a herramienta del Model Context Protocol (MCP) por paso.

Con 256.779.644 parámetros, el checkpoint conserva el backbone Idefics3 original y añade un codificador numérico de historial y cabezas de control personalizadas. Se entrenó mediante imitación de demostraciones más intervenciones tipo DAgger, con 18.994 ejemplos de entrenamiento y 7.132 de validación, seleccionando la época 3 de 4.

Su relevancia es acotada: es un experimento de investigación en simulación, no un modelo de propósito general. Solo se ha validado en aproximaciones finales centradas de dos millas náuticas con tiempo calmado, y no tiene capacidad demostrada en aeronaves reales, despegues, posiciones arbitrarias ni aproximaciones con turbulencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (backbone Idefics3) con codificador numérico de historial y cabezas de control añadidas |
| Parametros totales | 256.779.644 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT para las contribuciones originales; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Idefics3 de SmolVLM-256M-Instruct, cuya configuración original se conserva en `config.json`. Sobre ese backbone se añaden un codificador numérico de historial y cabezas de control específicas del simulador, que un pipeline estándar de generación de texto omitiría. El cargador `pilot.py` prepara una imagen RGB de 128 × 128 píxeles y un tensor de características de 21 × 48, y verifica los hashes del modelo y la configuración contra `identity.json`.

El ajuste fino incluyó los 256.779.534 parámetros. El proceso comenzó con demostraciones y continuó con intervenciones de profesor tipo DAgger recogidas en situaciones alcanzadas por el propio estudiante. En seis aproximaciones en Wichita, Omaha y St. Louis, el profesor de aterrizaje automático tomó el control a 35 m o 15 m sobre el terreno según lo programado; las acciones previas del estudiante alimentaron el historial y los 1.917 comandos aplicados por el profesor se convirtieron en nuevos objetivos de entrenamiento. El conjunto final tuvo 18.994 ejemplos de entrenamiento y 7.132 de validación, y se eligió la época 3 de 4 según el error de validación.

## Capacidades

- Generación de una llamada a herramienta MCP (`tool` y `arguments`) a partir de una observación pública y una imagen de cabina.
- Procesamiento de imágenes de cabina (RGB 128 × 128) junto con lecturas numéricas de instrumentos y navegación.
- Uso de historial de hasta 20 entradas previas de observación y comando aplicado.
- Control de vuelo simulado limitado a aproximaciones finales centradas de dos millas náuticas en tiempo calmado.
- Perfil de instrumentos `stock_c172_sp_shared_flight_data_v1` para X-Plane 12.
- No dispone de capacidades demostradas de generación de texto libre, razonamiento general, código, matemáticas ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por imitación y DAgger: el checkpoint sirve como caso reproducible de política visual-lenguaje entrenada con intervenciones de profesor en un simulador.
- Aterrizaje automático en X-Plane 12 bajo condiciones controladas: se integra con un cliente MCP que obtiene observaciones, valida llamadas y aplica comandos de `set_flight_controls`.
- Evaluación de agentes con tool calling en entornos simulados: el modelo emite una llamada MCP por paso, lo que permite estudiar bucles de decisión con historial acotado a 20 entradas.
- Banco de pruebas para verificación de hashes y carga offline: el script `pilot.py` y `identity.json` permiten comprobar integridad y reproducibilidad en pipelines de investigación.
- Estudio de políticas visuales de bajo coste: con 256M parámetros, es viable ejecutar inferencia en CPU para experimentos de bajo presupuesto.
- Comparación de estrategias de recogida de datos (demostraciones frente a DAgger) en tareas de control con observaciones multimodales.

## Benchmarks y rendimiento

Resultados del simulador publicados en la model card (vuelos en aeropuertos excluidos del entrenamiento y de la selección de checkpoint):

| Pista reservada | Aprobaciones estrictas | Vuelos admitidos |
|---|---:|---:|
| Indianapolis, KIND 05L | 5 | 5 |
| Columbus, KCMH 28L | 1 | 1 |
| Denver, KDEN 34L | 2 | 4 |

En total, el modelo aprobó 9 de 10 vuelos de desarrollo y 8 de 10 vuelos admitidos. Las comprobaciones estrictas incluyeron parada sostenida en pista, holgura respecto a los bordes, toma de contacto por debajo de 1,8 g, ausencia de rebote, tasa de descenso aceptable y evidencia válida de tiempos y controles del simulador. No se publicaron resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 256M parámetros en safetensors y un repo de 1,0 GB, la inferencia en fp32 rondaría aproximadamente 1 GB de pesos, aunque no se especifica en la documentación.
- GPU recomendadas: no disponibles; el ejemplo de la model card usa `device="cpu"`.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no se documenta ningún modelo concreto.
- Opciones de despliegue: el cargador propio `pilot.py` con Python 3.12 y la CLI de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y un pipeline estándar de generación de texto omitiría las cabezas personalizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arnavldk/SmolVLM-256M-Instruct_Pilot_1 | 256.779.644 | no disponible | Política de aterrizaje en X-Plane 12 (MCP) | MIT (contribuciones) / Apache 2.0 (base) | Hugging Face |
| HuggingFaceTB/SmolVLM-256M-Instruct | ~256M | no disponible en la información | VLM instructivo de propósito general | Apache 2.0 | Hugging Face |
| Otros modelos de pilotaje simulado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo para investigación en simulación: no hay capacidad demostrada en aeronaves reales, despegues, posiciones iniciales arbitrarias ni aproximaciones con turbulencia.
- Validado únicamente en aproximaciones finales centradas de dos millas náuticas con tiempo calmado.
- Las muestras de evaluación son pequeñas (10 vuelos de desarrollo, 10 admitidos) y describen solo las condiciones probadas.
- Riesgo de alucinación en la llamada a herramienta: el modelo propone comandos que un cliente separado debe validar antes de aplicarlos; el cargador no se conecta a X-Plane.
- El pipeline estándar de generación de texto no es suficiente: requiere `pilot.py` para incluir el codificador de historial y las cabezas de control.
- Licencia: la designación MIT cubre las contribuciones originales, pero el modelo base SmolVLM-256M-Instruct se distribuye bajo Apache 2.0; conviene revisar ambas condiciones antes de uso comercial.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el modelo no está orientado a generación de texto multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Arnavldk/SmolVLM-256M-Instruct_Pilot_1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/d039ab0d4b9311b617e8ffec1d06c8464364aeb3
- Resultado de búsqueda web no relacionado (actualización de SQL Server 2022): https://www.microsoft.com/en-us/download/details.aspx?id=108324
