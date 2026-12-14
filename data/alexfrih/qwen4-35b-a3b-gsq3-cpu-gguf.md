# alexfrih/Qwen4-35B-A3B-GSQ3-CPU-GGUF

## Resumen

Qwen4-35B-A3B-GSQ3-CPU-GGUF es un paquete de pesos GGUF preconvertidos y optimizados para inferencia exclusiva en CPU del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts desarrollado por el equipo Qwen de Alibaba. La conversión la publica el usuario alexfrih dentro del ecosistema de su motor qwen4-cpu, derivada de la cuantizacion GSQ-RCO de ISTA-DASLab y de la variante Swift de ukisai. El objetivo es permitir ejecutar un modelo de gran tamano en VPS economicos y CPUs de escritorio sin GPU y sin necesidad de cuantizar localmente.

El repositorio incluye dos variantes del mismo recetario (base y Swift) en shards de 13,16 GiB, junto con shortlists opcionales para reducir las cabezas de salida y una tabla de n-gramas de 20,3 GiB que se transmite desde NVMe. La receta combina expertos enrutados IQ3_XXS con routers en F32 intactos, tronco denso en Q4_0, Hyper-Connections en Q5_0 y una capa borrador MTP en Q2_K/Q4_0.

Su relevancia radica en que demuestra inferencia de un MoE de decenas de miles de millones de parametros en hardware de consumo sin GPU, con un consumo de RAM de aproximadamente 14 GiB y una aceleracion de 2,28x en tareas de codigo para la variante Swift. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Hyper-Connections y capa MTP (multi-token prediction) |
| Parametros totales | 56,4B (segun model card); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (la shortlist MTP es de 16.384 tokens, no equivale a la ventana de contexto) |
| Tipos de cuantizacion | Expertos enrutados IQ3_XXS, routers F32, tronco denso Q4_0, Hyper-Connections Q5_0, capa borrador MTP Q2_K/Q4_0, tabla n-gramas Q8_0 |
| Idiomas soportados | no disponible (shortlist opcional Latin/French/Code/Math) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 13,16 GiB + tabla n-gramas de 20,3 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 56,4B parametros totales y aproximadamente 3B activos por token, lo que explica la nomenclatura A3B. Incorpora Hyper-Connections, una tecnica de conexiones residuales mejoradas, y una capa de multi-token prediction (MTP) que actua como borrador para decodificacion especulativa. La conversion preserva los routers en F32 para mantener la precision del enrutamiento de expertos, mientras que los expertos se cuantizan a IQ3_XXS y el tronco denso a Q4_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion destacable de este paquete es el uso de una tabla de n-gramas externa de 20,3 GiB transmitida desde NVMe mediante `-dple`, junto con shortlists que reducen las cabezas de salida (15,16x mas pequena para el borrador MTP y 1,75x para la salida objetivo) para acelerar la decodificacion en CPU.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo, con la variante Swift optimizada especificamente para tareas de programacion (2,28x mas rapida en wall-clock en CPU).
- Razonamiento matematico, con shortlist opcional que incluye dominios Code y Math.
- Decodificacion especulativa mediante capa MTP y tabla de n-gramas.
- Soporte multilingue parcial a traves de la shortlist Latin/French (no confirmado como capacidad completa del modelo).
- Ejecucion en CPU pura sin GPU, con motor ik_llama.cpp / qwen4-cpu.

## Casos de uso

- Inferencia en VPS economicos: el paquete permite ejecutar un MoE de 56,4B parametros con unos 14 GiB de RAM en servidores sin GPU, ideal para prototipos y servicios de bajo coste.
- Asistencia de codigo en entornos sin GPU: la variante Swift reduce el tiempo de pared en tareas de programacion, adecuada para autocompletado y generacion de codigo en estaciones de trabajo de desarrollo.
- Procesamiento por lotes en escritorio: la tabla de n-gramas transmitida desde NVMe permite trabajos de generacion largos en CPUs de consumo sin cargar todo el modelo en RAM.
- Despliegue en entornos air-gapped: al ser pesos GGUF autocontenidos con licencia Apache-2.0, pueden instalarse en infraestructura aislada sin dependencias de servicios en la nube.
- Investigacion sobre cuantizacion extrema: sirve como referencia para estudiar el impacto de IQ3_XXS en expertos con routers F32 y tecnicas de shortlist en la calidad de salida.
- Servicios de texto multilingue de bajo coste: la shortlist Latin/French permite reducir la cabeza de salida para cargas centradas en esos idiomas y dominios.
- Experimentacion con decodificacion especulativa: la capa MTP y la tabla de n-gramas ofrecen un banco de pruebas para tecnicas de aceleracion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM estimada: aproximadamente 14 GiB para el modelo principal (shard de 13,16 GiB) mas la tabla de n-gramas de 20,3 GiB si se transmite en streaming desde NVMe.
- GPU: no requiere GPU; disenado para CPU pura.
- CPU: cualquier CPU de escritorio o VPS commodity; el rendimiento depende del numero de nucleos y del ancho de banda de memoria.
- Almacenamiento: NVMe recomendado para transmitir la tabla de n-gramas de 20,3 GiB con `-dple`.
- Despliegue: motor qwen4-cpu (basado en ik_llama.cpp); instalacion via script `install.sh` con variante base o `--variant swift`.
- Latencia y throughput: la variante Swift reporta 2,28x mas rapida en wall-clock para codigo y un 57,1% menos de tokens totales; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ3-CPU-GGUF (este) | 56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF CPU | Optimizado para CPU sin GPU |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original, requiere GPU o cuantizacion propia |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Cuantizacion GSQ-RCO de referencia |
| ukisai/Swift-Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Variante optimizada para codigo |

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS en expertos y Q4_0 en tronco puede degradar la calidad respecto al modelo original en precision completa; no se han publicado evaluaciones de la perdida de calidad.
- El modelo esta disenado exclusivamente para CPU; no se beneficia de aceleracion GPU y el throughput sera bajo comparado con despliegues en GPU.
- La tabla de n-gramas de 20,3 GiB debe descargarse por separado desde ISTA-DASLab y enlazarse como segundo shard; sin ella el paquete esta incompleto.
- Las shortlists reducen el vocabulario efectivo (142.208 de 248.320 tokens en la shortlist Latin/French/Code/Math), lo que puede limitar la cobertura en otros idiomas o dominios.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias sobre el comportamiento del modelo.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexfrih/Qwen4-35B-A3B-GSQ3-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor CPU y tooling: https://github.com/alexfrih/qwen4-cpu
