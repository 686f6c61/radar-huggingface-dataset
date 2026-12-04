# chrisuser/NeuroLD_0.1.0

## Resumen

NeuroLD 0.1.0 es un modelo de colocación de funciones (code layout) desarrollado por el usuario chrisuser, orientado a investigación. No es un modelo de lenguaje: es una red neuronal de grafos (graph neural network) de 59.011 parámetros que sugiere un orden de colocación para funciones compiladas por NeuroCC 0.4.0 dentro de un ejecutable Linux ELF. El objetivo es explorar si agrupar funciones relacionadas mejora el layout del binario, aunque el propio autor advierte que una sugerencia de orden no garantiza un programa más rápido.

El modelo consume tamaños de función en bytes, aristas dirigidas entre funciones relacionadas y pesos de relación, y devuelve una permutación de las funciones. Está pensado como componente auxiliar de la cadena NeuroCC (compilador) y NeuroLD (linker), no como herramienta autónoma: no compila código fuente ni genera ejecutables por sí mismo. Su relevancia es acotada y experimental, dentro de la investigación sobre optimización de layout de código mediante aprendizaje.

La arquitectura es una red de paso de mensajes con anchura 64 y tres capas, entrenada sobre grafos sintéticos con un profesor determinista (greedy placement más búsqueda local) frente a un proxy de distancia ponderada. La evaluación publicada usa exclusivamente métricas proxy, no aceleraciones medidas en tiempo de ejecución nativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (message-passing), anchura 64, 3 capas |
| Parámetros totales | 59.011 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo autónomo maneja 1–24 funciones; el software completo particiona grafos mayores) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que no hay fichero de licencia en el árbol NeuroLD) |
| Formato de pesos | safetensors (checkpoint `model.safetensors`), cargado con PyTorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal de grafos con paso de mensajes, anchura 64 y tres capas, que procesa grafos de funciones con atributos de tamaño (normalizados a alineación de 16 bytes) y aristas ponderadas. La salida es una ordenación de las funciones del grafo. El checkpoint contiene 59.011 parámetros y su SHA-256 de origen es `5dd12cc35b98baf7c9b803cbbc2faf0f6bc99c902ef0f9b87b8069d05dadd667`.

El entrenamiento se realizó sobre 192 grafos sintéticos y 512 tareas de imitación acotada, durante 4 épocas, con tamaños de grafo de [16, 32, 64, 128, 256, 512]. El profesor fue un colocador greedy determinista combinado con búsqueda local, optimizando un proxy de distancia ponderada. La evaluación se hizo sobre familias sintéticas y semillas reservadas, con recuentos de score de programa completo emparejados y excluyendo preprocesado y trabajo del decodificador. No se menciona RLHF, DPO ni ajuste por preferencias humanas.

## Capacidades

- Predicción de orden de colocación de funciones a partir de tamaños, aristas y pesos de relación.
- Procesamiento de grafos de funciones de hasta 24 nodos en el ejemplo autónomo incluido.
- Integración con el software NeuroLD completo, que particiona grafos mayores y contrasta las sugerencias con un método de layout determinista.
- Generación de una permutación de índices de función como salida.
- No realiza compilación, enlazado, generación de código máquina, ELF, PE, COFF ni relocaciones.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Exploración de layout de código en investigación: el modelo sugiere un orden de funciones compiladas por NeuroCC 0.4.0 para estudiar si la agrupación de funciones relacionadas reduce la distancia ponderada en el binario resultante.
- Prototipado de linkers experimentales: sirve como componente de sugerencia dentro de una cadena NeuroCC + NeuroLD, contrastando la propuesta neuronal con un layout determinista antes de enlazar.
- Evaluación de métodos de aprendizaje sobre grafos de funciones: el paquete incluye un ejemplo mínimo que permite reproducir la inferencia sobre grafos pequeños (1–24 funciones) en CPU.
- Particionado de programas grandes: combinado con el software NeuroLD completo, que divide el grafo en grupos y valida las sugerencias, puede aplicarse a programas de cientos de objetos.
- Docencia y experimentación con GNN aplicadas a compiladores: el modelo es pequeño (59.011 parámetros) y se carga en CPU, lo que facilita su uso en entornos de laboratorio.
- Verificación de rutas soportadas del compilador: el autor documenta un caso en el que una función de 344 bytes compilada por NeuroCC se colocó en un ELF Linux que devolvió el código de salida 42, útil como prueba de integración acotada.

## Benchmarks y rendimiento

| Escenario | Métrica (ratio proxy respecto a identidad) | Resultado |
|---|---|---|
| 512 objetos, familias sintéticas reservadas (6 grafos) | Jerarquía neuronal | 0,073 |
| 512 objetos, familias sintéticas reservadas (6 grafos) | Jerarquía determinista | 0,086 |
| Dos fixtures compilados de 514 objetos (experimento anterior) | Jerarquía neuronal | 0,338 |
| Dos fixtures compilados de 514 objetos (experimento anterior) | Jerarquía determinista | 0,368 |

Los valores son puntuaciones proxy de distancia ponderada, no aceleraciones medidas. El autor indica que los tiempos nativos del experimento con fixtures fueron ruidosos y que no se puede extraer una afirmación fiable de speedup nativo. El experimento de caché más amplio no produjo etiquetas fiables de ranking en tiempo de ejecución.

## Requisitos de hardware

- VRAM estimada: mínima; con 59.011 parámetros el checkpoint ocupa del orden de decenas de kilobytes en precisión estándar.
- GPU recomendadas: no necesarias; el ejemplo de carga usa `device="cpu"`.
- Cabe en cualquier GPU consumer e incluso en CPU sin problema.
- Opciones de despliegue: carga directa con PyTorch mediante `load_model` y `predict_order` del paquete; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia de inferencia del modelo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de colocación de funciones basados en GNN con características equiparables (tamaño, tarea y licencia).

## Limitaciones y advertencias

- El modelo optimiza un proxy sintético de distancia ponderada; no es un predictor de tiempo de ejecución.
- Los grafos grandes requieren particionado y búsqueda local determinista para una selección robusta de candidatos.
- El modelo autónomo no emite ELF, PE, COFF, relocaciones ni código máquina.
- No se debe ejecutar entradas binarias no confiables; hay que verificar las restricciones exactas y la semántica independiente de cualquier salida enlazada.
- El autor no declara licencia porque el árbol NeuroLD no incluye fichero de licencia; deben resolverse los términos de distribución antes de publicar o usar comercialmente.
- La compatibilidad general compilador-linker está en pruebas: la salida por defecto de NeuroCC 0.4.0 rechaza llamadas y relocaciones activas, por lo que el enlace general de programas NeuroCC arbitrarios no está establecido.
- El comportamiento nativo en CUDA y PE queda fuera de la verificación documentada.
- Riesgo de alucinación y sesgos: no aplicable en el sentido habitual de modelos de lenguaje, pero las sugerencias de orden pueden no ser óptimas y deben validarse con el linker.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisuser/NeuroLD_0.1.0
