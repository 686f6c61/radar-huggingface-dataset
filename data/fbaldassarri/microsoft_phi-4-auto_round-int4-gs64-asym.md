# fbaldassarri/microsoft_phi-4-auto_round-int4-gs64-asym

## Resumen

Este modelo es una cuantizacion de 4 bits de `microsoft/phi-4`, el modelo de lenguaje de 14.700 millones de parametros desarrollado por Microsoft Research. La cuantizacion la ha realizado el usuario fbaldassarri mediante Intel AutoRound v0.16.1, aplicando cuantizacion solo de pesos (WoQ) con el algoritmo SignRound. El resultado es un checkpoint INT4 con grupo de 64 y cuantizacion asimetrica que reduce el peso en disco a unos 11,5 GB y acelera la inferencia entre 2 y 3 veces, con una ligera perdida de precision respecto al modelo original en bfloat16.

El modelo base phi-4 es un transformer decoder-only de tipo denso (no es MoE) con arquitectura phi3, entrenado por Microsoft con un enfasis marcado en datos sinteticos de alta calidad y razonamiento. Esta version cuantizada mantiene la licencia MIT del original y esta pensada para inferencia en hardware Intel: CPU mediante intel-extension-for-pytorch, iGPU Arc y NPU de la serie Core Ultra mediante OpenVINO.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantizacion concreto con su receta de reproduccion completa; por otro, sirve como referencia para quien necesite desplegar phi-4 en entornos con memoria limitada o sin GPU dedicada. El checkpoint se creo en diciembre de 2026 y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, tipo phi3 (causal-lm) |
| Parametros totales | 2.971.571.200 (segun safetensors del repo cuantizado); el modelo base phi-4 declara 14.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base phi-4 soporta 16.384 tokens) |
| Tipos de cuantizacion | INT4, group size 64, asimetrica, weights-only (WoQ), algoritmo SignRound de AutoRound |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato auto_round), cargable con transformers |
| Version de AutoRound | 0.16.1 |
| dtype de calibracion | torch.bfloat16 |
| Muestras de calibracion | 64 |
| Iteraciones de ajuste | 200 |
| Longitud de secuencia de calibracion | 256 |
| Batch size de calibracion | 2 |
| Dispositivo de calibracion | CPU |
| Duracion de la cuantizacion | 42.811,7 s (713,5 min) |
| Tamano del repo | 11,5 GB |

## Arquitectura y entrenamiento

El modelo base phi-4 es un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni mecanismos de atencion lineal. Microsoft lo entreno con una combinacion de datos web filtrados y una proporcion elevada de datos sinteticos generados y curados, orientados a razonamiento matematico y codigo, seguido de fases de ajuste fino supervisado y optimizacion de preferencias. La model card del artefacto cuantizado no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos deben consultarse en la ficha del modelo original.

La innovacion tecnica de este checkpoint no esta en la arquitectura sino en el proceso de cuantizacion. Intel AutoRound aplica un ajuste de los parametros de redondeo mediante SignSGD sobre bloques individuales, minimizando la perdida de reconstruccion capa a capa en lugar de usar un redondeo ingenuo. La telemetria registrada muestra 40 bloques procesados, con una perdida final media de 0,00002 y una mejora media de 11,12x frente al redondeo round-to-nearest. El bloque 39 es el mas degradado (perdida 0,00011, mejora solo 1,46x), un dato relevante para quien evalue la calidad del artefacto en tareas sensibles a las capas finales.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat integrada (rol user/assistant).
- Razonamiento multi-paso y resolucion de problemas matematicos, heredado del entrenamiento del modelo base.
- Generacion y explicacion de codigo en lenguajes habituales.
- Comprension lectora y resumen de documentos dentro de la ventana de contexto del modelo base.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de modo thinking en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repo.
- No dispone de vision ni audio.

## Casos de uso

- Asistente conversacional en ingles sobre CPU Intel: el checkpoint esta calibrado y pensado para ejecutarse con intel-extension-for-pytorch, lo que permite desplegar un chatbot en servidores sin GPU dedicada con un peso de 11,5 GB en disco.
- Prototipado rapido en portatiles con Core Ultra: la ruta OpenVINO sobre NPU AI Boost hace viable ejecutar el modelo en local para pruebas de prompts y validacion de flujos conversacionales.
- Generacion de codigo en entornos de desarrollo con recursos limitados: el modelo puede autocompletar funciones y explicar fragmentos en ingles, integrable en editores o scripts de CLI.
- Educacion y tutoria automatizada: su capacidad de razonamiento matematico permite generar explicaciones paso a paso de ejercicios, con la ventaja de que el coste de inferencia en INT4 es bajo.
- Procesamiento por lotes de textos en ingles: clasificacion, extraccion y resumen de documentos en pipelines offline donde el throughput importa mas que la precision absoluta.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir la receta de reproduccion y la telemetria por bloque, sirve como banco de pruebas para medir el impacto de INT4 gs64 asimetrico frente a otros esquemas.
- Despliegue en dispositivos edge con iGPU Arc: la ruta intel-extension-for-pytorch permite servir el modelo en equipos compactos para tareas de asistencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas de reconstruccion por bloque durante la cuantizacion (perdida inicial media 3,9e-05, perdida final media 2,1e-05, factor de mejora medio 11,12x), que no son comparables con evaluaciones de tareas como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en INT4 con overhead de activaciones y cache KV; el checkpoint en disco ocupa 11,5 GB.
- GPU recomendadas: no requiere GPU dedicada; el artefacto esta optimizado para CPU Intel, iGPU Arc y NPU Core Ultra.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) mediante transformers con device_map="auto".
- Opciones de despliegue: transformers (ruta documentada), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU, y text-generation-inference segun la etiqueta del repo. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: la model card indica una aceleracion de 2-3x frente al modelo en bfloat16, sin cifras absolutas de tokens por segundo.
- Almacenamiento: 11,5 GB de repo, mas espacio temporal durante la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (phi-4 INT4 gs64 asym) | 14,7B (2,97B segun safetensors del repo) | no disponible | INT4 WoQ AutoRound | MIT | Hugging Face, 0 descargas |
| microsoft/phi-4 (original) | 14,7B | 16.384 | bfloat16 | MIT | Hugging Face, ampliamente usado |
| Otras cuantizaciones de phi-4 (GGUF, AWQ, GPTQ) | 14,7B | 16.384 | 4-8 bits | MIT | Hugging Face, varias comunidades |

La comparativa se limita al ecosistema phi-4 porque la informacion proporcionada no incluye datos de rendimiento frente a modelos de otros autores. La diferencia clave de este artefacto frente al original es el tamano (11,5 GB frente a unos 29 GB en bfloat16) y la orientacion explicita a hardware Intel.

## Limitaciones y advertencias

- La cuantizacion INT4 gs64 introduce una perdida de precision que la propia model card califica de "ligera"; el bloque 39 muestra una degradacion 23 veces superior a la mediana, lo que puede afectar a tareas que dependen de las capas finales.
- El modelo solo declara soporte de ingles; no debe usarse para produccion en otros idiomas sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala, agravado por la cuantizacion en tareas de razonamiento largo.
- No se documentan evaluaciones de sesgo ni de seguridad para este checkpoint concreto; deben asumirse los sesgos del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El campo `inference: false` en la model card sugiere que el autor no garantiza la inferencia con todas las herramientas estandar; la ruta validada es transformers con la plantilla de chat.
- El repositorio no tiene descargas ni validacion externa, por lo que la calidad del artefacto no esta contrastada por la comunidad.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_round-int4-gs64-asym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Framework de cuantizacion Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de reproduccion: https://git.epicdynamic.com/auto-round-pipeline
