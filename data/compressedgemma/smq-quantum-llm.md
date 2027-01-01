# CompressedGemma/SMQ-Quantum-LLM

## Resumen

SMQ-Quantum-LLM (denominado QuantLLM en su model card) es un simulador híbrido de circuitos cuánticos que combina un modelo neuronal de puertas lógicas con un motor de simulación geométrico llamado Triple. Lo desarrolla el usuario CompressedGemma y se publica bajo licencia Apache 2.0. Su objetivo es calcular amplitudes complejas, estimar observables, predecir probabilidades de medición y muestrear bitstrings a partir de circuitos expresados, entre otros formatos, en OpenQASM 2.

El componente neuronal es un modelo PyTorch de 578.465 parámetros, con atención entre cables cuánticos y un decodificador causal autoregresivo, entrenado sobre circuitos sintéticos de entre dos y seis qubits. El motor Triple evita almacenar el vector de estado completo separando registros independientes y representando correlaciones mediante coordenadas de paridad, lo que permite describir de forma compacta estados con un número exponencial de amplitudes.

Su relevancia radica en que aborda el cuello de botella de memoria de la simulación cuántica clásica: un vector de estado denso de 30 qubits requiere 16 GiB y uno de 40 qubits, 16 TiB. Según la model card, Triple representó de forma compacta un circuito de 2.048 qubits con entrelazamiento máximo entre sus dos mitades usando unos 1,5 MiB de datos numéricos compilados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo neuronal autoregresivo con atención entre cables (decodificador causal) combinado con un motor de simulación geométrico (Triple) basado en paridades |
| Parámetros totales | 578.465 (componente neuronal PyTorch) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (opera sobre secuencias de puertas y registros de cables; sin ventana declarada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (se menciona un modelo PyTorch; el tamaño del repositorio es de 0,0 GB) |

## Arquitectura y entrenamiento

QuantLLM trata un circuito como una secuencia de operaciones sobre cables con nombre. El modelo neuronal aprende cómo la identidad de la puerta y los ángulos de rotación determinan las entradas reales e imaginarias de la matriz de la puerta: 2 × 2 para operaciones de un qubit y 4 × 4 para operaciones de dos qubits. Además, mantiene una representación aprendida de cada cable, con atención que permite mover información entre cables y un decodificador causal que utiliza los bits ya medidos para ajustar las probabilidades de las mediciones posteriores.

El entrenamiento se realizó sobre circuitos sintéticos de dos a seis qubits, con un simulador de referencia que proporcionaba matrices de puerta, observables intermedios, distribuciones de medición y vectores de estado completos. Una parte recurrente del modelo predice el estado en evolución y la función de pérdida se basa en el solapamiento con cada estado de referencia, lo que hace el entrenamiento sensible a la fase relativa: dos estados con los mismos recuentos de medición pueden comportarse de forma distinta tras la siguiente puerta.

El motor Triple construye el estado complejo a partir de las matrices de puerta predichas, sigue la fase a lo largo del circuito y combina amplitudes cuando convergen distintos caminos. La misma regla aprendida de puerta se aplica en cualquier posición de cable, lo que permite usar un único conjunto de pesos en circuitos mucho más anchos que los de entrenamiento; la precisión a mayor profundidad depende de cómo se acumulen los errores del operador. La representación geométrica asigna a cada par de bits tres coordenadas (dos signos, con 0 → +1 y 1 → −1, y su producto, que codifica el XOR o paridad), formando un tetraedro; puertas como CNOT se traducen en permutaciones de ejes y factores de fase dependientes de la paridad.

## Capacidades

- Simulación de circuitos cuánticos ideales que parten del estado todo ceros y se miden al final.
- Cálculo de amplitudes complejas para bitstrings concretos.
- Estimación de observables intermedios y finales.
- Predicción de distribuciones de probabilidad de medición.
- Muestreo de bitstrings.
- Soporte de circuitos expresados en OpenQASM 2, además de secuencias de puertas con ángulos de rotación.
- Aprendizaje de matrices de puerta de 1 y 2 qubits (2 × 2 y 4 × 4) a partir de identidad y ángulos.
- Modelado de correlaciones entre cables mediante atención y representación de paridades.
- Decodificación causal condicionada por los bits ya medidos.
- Representación compacta de estados con correlaciones de largo alcance (experimento de 2.048 qubits con rango de Schmidt de 2^1024).
- No se documentan capacidades de generación de texto general, código, visión, audio ni tool calling.

## Casos de uso

- Verificación de circuitos en OpenQASM 2: el modelo ingiere circuitos escritos en este formato y devuelve amplitudes, probabilidades de medición y muestras, lo que permite comprobar el comportamiento esperado de un circuito antes de ejecutarlo en hardware real.
- Estudio de circuitos con correlaciones de largo alcance: en circuitos con Hadamard, T y controlled-Z que enlazan mitades del registro, Triple representa la fase mediante paridades en lugar del vector de estado completo, algo útil para analizar familias de circuitos con estructura algebraica conocida.
- Docencia e investigación en computación cuántica: al disponer de un simulador de referencia que genera vectores de estado y observables intermedios, el modelo sirve para ilustrar conceptos como fase relativa, paridad y entrelazamiento en registros pequeños (2 a 6 qubits) donde se puede comparar con exactitud.
- Prototipado de algoritmos antes de escalar: permite estimar la distribución de mediciones de un circuito pequeño y decidir si merece la pena trasladarlo a un simulador denso o a hardware, reduciendo el consumo de memoria en las fases exploratorias.
- Análisis de acumulación de errores del operador: como la misma regla de puerta se aplica en todas las posiciones, se pueden estudiar circuitos de mayor profundidad y comparar la deriva de fase frente a la simulación exacta.
- Experimentos de simulación con presupuesto de memoria limitado: en el caso documentado de una amplitud de un circuito aleatorio de 200 qubits, el cálculo planificado con el método convencional excedía el presupuesto de memoria; la representación por paridades ofrece una alternativa cuando el estado admite una regla compacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos de rendimiento presentes en la model card son de fidelidad interna del experimento de 2.048 qubits: sobre 64 amplitudes individuales, la mayor diferencia absoluta en logaritmo de magnitud fue de aproximadamente 1,23 × 10⁻⁶ y la mayor distancia entre factores de fase unitarios fue inferior a 9 × 10⁻¹⁴. El registro compilado ocupó unos 1,5 MiB de datos numéricos, excluyendo el modelo neuronal y la sobrecarga del entorno de ejecución, con 5.001 paridades distintas almacenadas.

## Requisitos de hardware

- VRAM para el componente neuronal: no disponible de forma explícita; con 578.465 parámetros en precisión de 32 bits ocupa del orden de 2,3 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- VRAM para el motor Triple: depende del circuito; la model card indica unos 1,5 MiB de datos numéricos compilados en el experimento de 2.048 qubits, excluyendo modelo y sobrecarga. El vector de estado denso equivalente sería inalcanzable (16 GiB para 30 qubits, 16 TiB para 40 qubits).
- GPU recomendadas: no se especifican en la documentación. Por el tamaño del modelo, cualquier GPU con soporte PyTorch es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño de 578.465 parámetros; no se indican modelos concretos.
- Opciones de despliegue: el componente neuronal es un modelo PyTorch, por lo que se desplegaría con PyTorch estándar; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros simuladores cuánticos ni con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado con circuitos sintéticos de dos a seis qubits; la extrapolación a circuitos mucho más anchos se apoya en reutilizar la misma regla de puerta en todas las posiciones, pero la precisión a mayor profundidad depende de la acumulación de errores del operador, que la model card no cuantifica.
- El motor Triple está diseñado para circuitos ideales que parten del estado todo ceros y se miden al final; no cubre ruido, decoherencia ni mediciones intermedias con colapso, según la descripción disponible.
- La ganancia de memoria es exponencial solo cuando el estado admite una regla compacta; circuitos pequeños pueden forzar al simulador a seguir muchas alternativas independientes y anular la ventaja.
- La model card está truncada en la información disponible (se corta en "A final layer"), por lo que faltan detalles sobre capas finales, límites de aplicación y evaluación.
- No hay datos publicados de benchmarks externos, idiomas, cuantización ni formato de pesos, lo que dificulta evaluar el rendimiento frente a simuladores convencionales.
- El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que sugiere que los pesos podrían no estar publicados o no ser accesibles; conviene verificarlo antes de integrarlo en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales.
- Riesgo de alucinación en el sentido de que las matrices de puerta son predichas por un modelo neuronal y no calculadas exactamente; los errores pueden propagarse a amplitudes y probabilidades.

## Enlaces

- Hugging Face: https://huggingface.co/CompressedGemma/SMQ-Quantum-LLM
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/69de1a493a21cb7c029dc694/CB7oFimecWUzZGliVzu4q.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
