# JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF

## Resumen

Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF es una cuantización GGUF en formato IQ3_XXS de un modelo MoE de 95.192.439.439 parámetros totales (unos 95B) con 7B de parámetros activos, publicada por el usuario JackAgentLead sobre el modelo base ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF. Se distribuye dentro de la librería llama.cpp, con pipeline image-text-to-text, etiquetas de vision-language, tool-calling y agentic, y una ventana declarada de 128k tokens en las pruebas descritas por el autor.

El problema que aborda no es el rendimiento en métricas clásicas, sino las regresiones de comportamiento que introduce la cuantización agresiva a 3 bits en un MoE de 512 expertos: en sesiones de codificación y agentes (MCP) el modelo entra en bucles de duda ("Perhaps", "Could", "Maybe", "Hmm"), reescribe ficheros completos dentro de la zona de razonamiento hasta agotar el contexto y filtra narración de estado antes de invocar herramientas. El autor aplica "Trace-Driven Anchor Calibration": un ajuste del plantilla de chat incrustada en el tokenizador (4.958 bytes, SHA-256 a6569b8e826edb51) y un amortiguamiento FP16 de 0,97 sobre las escalas de bloque de 13 de las 262.144 filas (0,0050%) de output.weight, dejando intactas las filas de verificación ("Wait", "Actually", "Should") a 1,0000.

Es relevante porque propone una vía de bajo coste y sin reentrenamiento para recuperar comportamiento de agentes en modelos de razón cuantizados que corren en GPUs de consumo de 16 GB con descarga de expertos a CPU, y porque documenta un método reproducible de evaluación en lazo cerrado en lugar de confiar en perplejidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer, 512 expertos, formato Mistral-5 / Tekken-v7, vocabulario de 262.144 tokens |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 128k tokens (usada en las pruebas del autor; no figura como límite oficial del modelo) |
| Tipos de cuantizacion | IQ3_XXS en el grueso de los pesos, con output.weight en IQ4_XS; calibración con imatrix |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); tamano del artefacto validado 34,47 GB; tamano del repo 77,4 GB |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 512 expertos con 95B de parámetros totales y 7B activos por token, sobre una base de tipo Mistral-5 con vectorizador Tekken-v7 de 262.144 entradas. La cabecera de salida (output.weight) se mantiene en IQ4_XS mientras el resto se comprime a IQ3_XXS con matriz de importancia (imatrix), de modo que el artefacto principal ocupa 34,47 GB. No se detallan en la información disponible ni el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF o DPO.

La intervención específica de esta publicación no es entrenamiento: es una calibración derivada de trazas ("Trace-Driven Anchor Calibration") que combina dos capas. La primera es la higiene del chat template, reescrito en el propio tokenizador para eliminar etiquetas de control literales del texto y la narración previa de turnos de herramientas, lo que evita que el modelo razone en prosa dentro de la zona de pensamiento y que filtre estado antes de llamar a una herramienta. La segunda es un amortiguamiento de las escalas de bloque (d) en FP16 con factor 0,97 aplicado a 13 filas de 262.144 (0,0050%) de output.weight, calculado directamente desde el base sin tocar ("rest_eq = True"), lo que deja las filas de verificación a 1,0000. La publicación del 28 de diciembre de 2026 reduce el énfasis inicial en la reducción de tokens frente a un equilibrio mayor. No se menciona decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento avanzado, con gestión de "max effort" (razonamiento máximo) documentada en las pruebas.
- Codificación: genera proyectos completos en lenguajes como JavaScript y HTML; en la prueba de sandbox orbital produjo JavaScript válido y en la de creación de ficheros un index.html válido sin negativas.
- Llamada a herramientas (tool calling) y uso de función en bucle, con soporte para diálogo de tipo MCP; declara 0 fugas de prosa en turnos de herramientas en 18 de 18 ejecuciones.
- Comportamiento agente multietapa: listado de directorio, escritura de ficheros y edición directa mediante herramientas, tras corregir la ambigüedad del chat template que hacía que los agentes de código no invocasen herramientas de edición de ficheros.
- Multimodalidad de entrada texto-imagen (pipeline image-text-to-text), aunque no se detallan tareas de visión concretas.
- Ventana de trabajo de hasta 128k tokens en horizontes largos de construcción.
- Ajuste de esfuerzo de razonamiento (los modos "max" / "off" se describen respecto al base de referencia).

## Casos de uso

- Agentes de codificación autónomos: el modelo puede ejecutar bucles de edición con herramientas sobre ficheros reales; la corrección del chat template hace que llame directamente a herramientas de edición en lugar de narrar la intención, y el tarado elimina reescrituras completas repetidas dentro de la zona de razonamiento.
- Construcción de proyectos de 128k tokens en un solo horizonte: el autor valida casos de hasta 120.000 tokens de generación máxima con JS válido, lo que encaja en tareas de generación de prototipos o scripts largos que requieren coherencia mantenida durante decenas de miles de tokens.
- Integración con MCP (Model Context Protocol): el modelo muestra 0 fugas de estado en turnos de herramientas, por lo que es adecuado como cliente de herramientas en orquestaciones donde cualquier texto extraño rompe el analizador del protocolo.
- Asistentes de edición de repositorio: combinación de list_dir y write_file en un flujo controlado, útil para rellenar ficheros de configuración, index.html o esqueletos de proyecto a partir de una especificación.
- Ejecución local en estación de trabajo con GPU de 16 GB: con cuantización IQ3_XXS y descarga de expertos a CPU permite servir un MoE de 95B en hardware de consumo, escenario pensado para desarrollo privado de agentes sin depender de la nube.
- Evaluación comparativa de cuantizaciones: el método de calibración descrito sirve como caso de estudio para equipos que cuantizan modelos de razón y quieren medir degradación de comportamiento en lazo cerrado en lugar de perplejidad.
- Prototipado de agentes de visión y texto: al declarar pipeline image-text-to-text, se puede usar como base para flujos donde se combinan capturas o diagramas con instrucciones textuales de edición, aunque la información disponible no detalla el rendimiento en visión.

## Benchmarks y rendimiento

Los únicos resultados publicados son los del autor, en su propio banco de pruebas y sin comparativa externa alineada. Se reproducen tal cual, con la advertencia de que no son benchmarks estándar como MMLU o HumanEval. En la model card aparece además la broma "Trust Me, Bro: 110%", que no debe tomarse como dato.

| Prueba | Configuración | Resultado Jack v3 (IQ3_XXS) | Base de referencia |
|---|---|---|---|
| Sandbox orbital de gravedad a 128k | seeds 107 y 419, max_tokens 120.000, esfuerzo max | 2/2 PASS; 91.079 tokens de razonamiento (36.315 en seed 107, 54.764 en seed 419); −51,1% frente a base | 186.061 tokens de razonamiento |
| Suite profunda de uso de herramientas (eval_deep_tools) | 6 seeds: 6, 107, 419, 523, 883, 911 | 18/18 PASS, issues = [], 0 fugas de prosa en turnos de herramientas, 0 stubs, 0 errores | no disponible |
| Creación de ficheros por agente (list_dir + write_file) | seed 1337, esfuerzo max | 2.615 tokens de razonamiento frente a 5.405 (−51,6%); 226,4 s frente a 256,4 s; 0 fugas de herramientas frente a 2 del base; index.html válido sin negativa | 5.405 tokens; 256,4 s; 2 fugas |

## Requisitos de hardware

- VRAM estimada: el artefacto principal pesa 34,47 GB en IQ3_XXS con output.weight en IQ4_XS; el repo completo ocupa 77,4 GB. Con descarga de expertos a CPU, el autor indica que el modelo es práctico en GPU de consumo de 16 GB.
- GPU recomendadas: no hay lista explícita en la información disponible; por volumen de pesos, encaja en GPUs de 24 GB o más (RTX 4090, A6000) con o sin descarga de expertos, y en A100/H100 de 80 GB si se quiere mantener todo en VRAM. Con 16 GB es necesario el modo de descarga de expertos a CPU.
- Compatibilidad con GPU de consumo: sí, según el autor, con 16 GB y offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (librería declarada) y llama-server, versión b13728 citada en las pruebas; GGUF permite también otros motores compatibles, no confirmados en la ficha. La etiqueta endpoints_compatible figura en Hub.
- Latencia y rendimiento: en la prueba de creación de ficheros, 226,4 s para 2.615 tokens de razonamiento, es decir, del orden de 11,6 tokens por segundo en la configuración de prueba del autor. No se publican más cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS | 95B totales / 7B activos (MoE, 512 expertos) | 128k en pruebas del autor | 18/18 PASS en eval_deep_tools; −51,1% de tokens de razonamiento frente al base en 128k | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, 2.240 descargas, 4 likes |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_XXS (base) | 95B / 7B activos | no disponible | 186.061 tokens de razonamiento en el sandbox; 2 fugas de herramientas en creación de ficheros | no disponible (base de la jerarquía) | GGUF en Hugging Face |
| Jack-v.3-Sub-Agent-MTP (dense 27B MTP, citado por el autor) | 27B | no disponible | Método de calibración previo; sin resultados comparables en la información disponible | no disponible | no disponible |

No hay datos de benchmarks públicos de terceros ni comparaciones con otros MoE de 95B en la información disponible.

## Limitaciones y advertencias

- Es un proyecto de investigación en curso según el propio autor, que declara que no es "el mejor tune" sino una demostración; el benchmark presentado no es estándar y no es verificable de forma independiente.
- La cuantización IQ3_XXS introduce regresiones de comportamiento ya documentadas en el propio texto: bucles de duda, reescrituras completas dentro de la zona de razonamiento y filtrado de estado en llamadas a herramientas. El ajuste las mitiga, no las elimina de forma garantizada.
- El ajuste se basa en 13 filas de 262.144 (0,005%) de output.weight y en un cambio de plantilla de chat; es altamente sensible: el autor describe que al amortiguar "maybe"/"Maybe" la variante minúscula con espacio ("Ġperhaps") saltó de 2 a 191 apariciones hasta aplicar corrección.
- Los resultados proceden de pruebas del propio autor con 6 seeds y configuración fija de llama-server; el riesgo de sobreajuste al banco de pruebas es relevante.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación; deltas de comportamiento en dominios fuera de herramienta y código no están evaluados.
- La licencia es la mistral-5-ecosystem-open-weight-license, no una licencia Apache o MIT; hay que revisar LICENSE.md antes de cualquier uso comercial y verificar obligaciones de atribución o restricciones de uso.
- El hash SHA-256 del chat template incrustado (a6569b8e826edb51) hace que cualquier conversión o re-empaquetado posterior deba revisarse, ya que un template distinto cambia el comportamiento del modelo.
- Al correr con descarga de expertos a CPU, la latencia puede degradarse de forma notable según el hardware; las cifras de velocidad del autor (unos 11,6 tokens/s) corresponden a su propia configuración y no son garantía.
- La afirmación sobre capacidades de visión deriva de la etiqueta image-text-to-text y no de detalles técnicos publicados; conviene validarla antes de depender de ella en producción.

## Enlaces

- [Modelo en Hugging Face: JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF](https://huggingface.co/JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF)
- [Modelo base: ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF)
- [Repositorio GitHub de Jack Kernel](https://github.com/mlangford75-lgtm/Jack-Kernel)
- [Fichero LICENSE.md del modelo](https://huggingface.co/JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF/blob/main/LICENSE.md)
- Contacto del autor: mlangford75@protonmail.com (Jonathan Michael Langford)
