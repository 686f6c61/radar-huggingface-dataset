# Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant-MLX es un drafter de bloques (block drafter) para decodificacion especulativa del modelo Muse-Glimmer-1.5-30B-INT4-assistant de Meta, reempaquetado en formato MLX por el usuario Avifenesh. No es un modelo generativo completo, sino un componente auxiliar que acelera la inferencia del modelo objetivo prediciendo varios tokens por paso, que luego se verifican en paralelo. El repo ocupa 1,9 GB y contiene 81 tensores: 36 matrices cuantizadas a 4 bits con codigos byte a byte identicos a los del modelo base en la revision `1966a87a`, y 45 tensores copiados sin modificaciones.

Su relevancia practica es directa para usuarios de Apple Silicon: en un M5 Pro con 64 GB y oMLX 0.8.7, el drafter eleva la velocidad de decodificacion de 16,4 a hasta 34,5 tokens por segundo en ocho tareas mixtas. La licencia es Apache 2.0 y la arquitectura subyacente se etiqueta como qwen3, con cuantizacion INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en qwen3 (etiqueta del repo); drafter de bloques para decodificacion especulativa |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (36 matrices cuantizadas a 4 bits; 45 tensores en el formato original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX) |

## Arquitectura y entrenamiento

El artefacto es un drafter de bloques DFlash-2 para decodificacion especulativa, es decir, un modelo auxiliar que propone secuencias de tokens candidatas que el modelo objetivo Muse-Glimmer-1.5-30B-INT4-assistant verifica en un solo paso forward. La arquitectura se etiqueta como qwen3 en los metadatos del repositorio, pero no se detallan capas, dimensiones ni datos de entrenamiento del drafter en la informacion disponible.

El proceso de conversion se realizo con `myron quant import-glimmer` desde la herramienta myron (repositorio en GitHub), y el recibo de la operacion se conserva en `myron-import.json`. Los 36 tensores cuantizados mantienen los codigos de 4 bits identicos a los de Meta, y el resto se copia tal cual. No se documenta si el drafter fue entrenado por Meta o por el autor del reempaquetado, ni se describen datos de entrenamiento, RLHF o DPO.

## Capacidades

- Decodificacion especulativa por bloques: predice multiples tokens candidatos para acelerar la generacion del modelo objetivo.
- Compatibilidad con oMLX 0.8.7: se configura como DFlash draft model del modelo objetivo, con la cuantizacion en carga desactivada porque los pesos ya estan cuantizados.
- Preservacion de la fidelidad del modelo base: en texto greedy, la salida con drafter coincide con la salida sin drafter hasta el primer empate entre los dos tokens mas probables del top-2.
- Aceleracion medida: de 16,4 a hasta 34,5 tok/s en M5 Pro con 64 GB en ocho tareas mixtas.
- No es un modelo autonomo: no genera texto por si solo ni soporta tool calling, agentes, vision o capacidades multilingues propias; hereda las del modelo objetivo con el que se empareja.

## Casos de uso

- Inferencia local acelerada en Apple Silicon: emparejado con Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX en oMLX, duplica aproximadamente el throughput de decodificacion en un M5 Pro con 64 GB, lo que hace viable la generacion interactiva de un modelo de 30B en un portatil.
- Asistentes de codigo en local: al reducir la latencia por token, mejora la experiencia de autocompletado y chat en editores sobre hardware Apple, sin depender de la nube.
- Procesamiento por lotes de documentos: en tareas de resumen o extraccion donde el cuello de botella es la generacion, el incremento de 16,4 a 34,5 tok/s reduce a la mitad el tiempo total de ejecucion.
- Evaluacion reproducible de decodificacion especulativa: el repositorio incluye la configuracion exacta (oMLX 0.8.7, ajustes de muestreo de la model card) para comparar salidas con y sin drafter y medir la tasa de coincidencia greedy.
- Despliegue de bajo consumo en estaciones de trabajo Mac: permite servir un modelo de 30B cuantizado a INT4 con latencia aceptable para uso individual o equipos pequenos, sin GPU dedicada.
- Integracion en pipelines de generacion con verificación estricta: al garantizar coincidencia greedy hasta el primer empate del top-2, es adecuado para tareas donde la determinismo de la salida importa, como generacion de codigo o extraccion estructurada.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput sin drafter | 16,4 tok/s | M5 Pro, 64 GB, oMLX 0.8.7, ocho tareas mixtas |
| Throughput con drafter | Hasta 34,5 tok/s | M5 Pro, 64 GB, oMLX 0.8.7, ocho tareas mixtas |
| Fidelidad greedy | Identica hasta el primer empate del top-2; 1 de 3 prompts identico al final y 2 divergen en un empate a menos de 2 pasos BF16 de los logits | Build de 16,5 GB (oQ4e-MLX) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un drafter y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- Almacenamiento: 1,9 GB para el drafter, ademas del modelo objetivo (el build de 16,5 GB oQ4e-MLX se menciona como referencia).
- VRAM/unified memory: no disponible de forma especifica; el entorno medido es un M5 Pro con 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M5 Pro con 64 GB es el unico entorno medido). No hay datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en Apple Silicon de gama alta con memoria unificada suficiente para el modelo objetivo mas el drafter.
- Opciones de despliegue: oMLX 0.8.7 (unico runtime documentado), configurando la carpeta como DFlash draft model y desactivando la cuantizacion en carga.
- Latencia y throughput: 16,4 a 34,5 tok/s en el entorno medido; no hay datos de latencia por token ni de otros dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano repo | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX | Drafter DFlash-2 para Muse-Glimmer 1.5 30B | 1,9 GB | INT4 | Apache 2.0 | MLX / oMLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Modelo objetivo (base) | No disponible | INT4 | Apache 2.0 (segun el repo) | No disponible |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX | Modelo objetivo en layout MLX | No disponible | INT4 | Apache 2.0 | MLX / oMLX |
| Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX | Build alternativo de 16,5 GB | 16,5 GB | oQ4e | Apache 2.0 | MLX / oMLX |

No se dispone de datos de otros drafters de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con Muse-Glimmer-1.5-30B-INT4-MLX en oMLX; no genera texto por si solo.
- Divergencia greedy: en 2 de 3 prompts probados la salida con drafter se separa de la salida sin drafter en un empate del top-2, aunque a menos de 2 pasos BF16 de los logits; no es una garantia de identidad absoluta.
- Dependencia de revision: los codigos cuantizados son identicos al modelo base en la revision `1966a87a`; cambios en el modelo base pueden invalidar la correspondencia.
- Runtime limitado: solo se documenta oMLX 0.8.7; no hay soporte conocido para vLLM, llama.cpp, Ollama o TGI.
- Hardware limitado: solo hay mediciones en Apple Silicon (M5 Pro, 64 GB); el rendimiento en otros chips o en GPU NVIDIA no esta documentado.
- Licencia y politica de uso: la licencia y la politica de uso son las de Meta, sin cambios; conviene verificar los terminos del modelo base antes de uso comercial.
- Sin datos de idiomas, contexto ni sesgos: la informacion disponible no cubre estos aspectos, por lo que deben heredarse del modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo en MLX: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Build alternativo oQ4e: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Herramienta de importacion myron: https://github.com/avifenesh/myron
- Resultado de busqueda web (no relacionado con el modelo): https://github.com/tw93/Waza
