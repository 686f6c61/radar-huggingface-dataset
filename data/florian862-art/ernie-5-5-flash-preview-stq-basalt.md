# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es una cuantización de precisión mixta (esquema STQ `PAIR1` v8 basado en trellis coding) del modelo MoE Baidu ERNIE-5.5-Flash-Preview en su versión BF16, publicada por el usuario `florian862-art` para el motor de inferencia Basalt. El pack ocupa 108,51 GiB (2,750 bits por peso) y está diseñado para ejecutarse en estaciones de trabajo con entre 128 y 192 GB de RAM y una GPU de al menos 16 GB de VRAM, sin recurrir a memoria de disco (0% de spill a NVMe).

El modelo base es un transformer de mezcla de expertos con 42 capas MoE y 21.504 expertos enrutados, sin tabla Engram/PLE. La cuantización se realizó directamente desde los pesos BF16 oficiales de Baidu, sin repacking intermedio de terceros, lo que evita el doble redondeo. La propuesta resulta relevante porque reduce el tamaño un 30,1% (46,8 GiB) frente al pack MXFP4 oficial de 155,27 GiB manteniendo una fidelidad medida de 1,090× en ratio de perplejidad sobre WikiText-2.

El autor reporta 1.679 descargas y 4 likes en Hugging Face. Requiere compilar el motor Basalt desde el PR #2335, todavía no fusionado en la rama `main` upstream, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 42 capas MoE con 21.504 expertos enrutados |
| Parametros totales | No disponible (tag "moe"; descripción de modelo "300B-class MoE") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ PAIR1 v8 (trellis coding con ranuras rotadas por Hadamard), 2,750 bpw; tronco Q8_0/BF16; drafter DSpark de 3 etapas |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | STQ-Basalt (formato nativo del motor Basalt) |

Otros datos: tamaño del repositorio 224,6 GB; modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`; pipeline text-generation; librería `basalt`. Desglose de la cuantización reportado por el autor: 87,12 GiB en expertos enrutados, tronco en Q8_0/BF16 y 10,28 GiB en el drafter DSpark de 3 etapas.

## Arquitectura y entrenamiento

Se trata de una cuantización de un transformer MoE propiedad de Baidu, según los tags del repo. El pack tiene 42 capas MoE y 21.504 expertos enrutados. El autor indica que, a diferencia de DeepSeek o Hy4, ERNIE-5.5-Flash no tiene tabla Engram/PLE, de modo que el fichero de 108,51 GiB contiene el modelo activo completo.

La cuantización se hizo desde cero desde los pesos BF16 oficiales con la infraestructura STQ: codificación trellis estructurada sobre tiles de pesos rotados con Hadamard, asignación de bits por experto (mayor precisión en expertos de alta influencia, menor en los fríos) y compensación de error dependiente de activaciones. Se incluye un drafter DSpark de 3 etapas para decodificación especulativa. Los detalles del entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en inglés, chino y otros idiomas (categoría multilingüe).
- 21.504 expertos enrutados y 42 capas MoE, pensados para razonamiento, código y conversación.
- Decodificación especulativa mediante el drafter DSpark de 3 etapas (aceptación estructural del 99,4% según el autor).
- Ejecución multi-GPU con `--gpu-mode peer` y ranuras peer compactas en Basalt.
- Análisis en long-context con estabilidad declarada (0 bucles severos de degeneración en 36 conversaciones de código, razonamiento y chat).
- Tool calling, function calling y modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de clase 300B en estaciones de trabajo de 128–192 GB de RAM con una GPU de 16 GB o superior: el pack reducido a 108,51 GiB permite cargar el modelo completo sin spill a disco.
- Asistencia de código y razonamiento en entornos de desarrollo con privacidad: el autor mide 93,58% de Top-1 multi-dominio y 0,000016 de KLD mediana en 36 conversaciones de código y chat.
- Servicio multi-usuario con decodificación especulativa: las cifras de 266 t/s en modo estructurado y 108 t/s en conversación y prosa, junto con 3.039 t/s de prefill en estaciones dual-GPU, lo hacen viable para atender peticiones concurrentes cuando la componente de generación es crítica.
- Procesado por lotes de documentación bilingüe inglés-chino en entornos sin Internet (por ejemplo, sectores regulados), apoyándose en la capacidad multilingüe del modelo base.
- Sustitución del pack MXFP4 oficial en pipelines existentes de Basalt: libera 46,8 GiB de memoria, lo que reduce la presión sobre VRAM y placa al servir un modelo grande en equipos con menos RAM.
- Investigación y evaluación reproducible de cuantización MoE: la publicación permite comparar perplejidad (1,090× WikiText-2) y precisión Top-1 frente a cuantizaciones escalares o de bloque (IQ, Q_K, MXFP4) a la misma tasa de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor refiere las siguientes métricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Ratio de perplejidad WikiText-2 | 1,090× (+0,086 nats, referencia-independiente) |
| Top-1 multi-dominio | 93,58% |
| KLD mediana (36 conversaciones) | 0,000016 |
| Bucles severos de degeneración | 0 |
| Aceptación estructural DSpark | 99,4% |
| Velocidad de decodificación | 266 t/s (estructurado) y 108 t/s (conversión/prosa) |
| Prefill en estaciones dual-GPU | 3.039 t/s |

No se informan resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: modelo completo de 108,51 GiB residente repartido entre RAM y GPU; la configuración de referencia exige 128–192 GB de RAM más una GPU de al menos 16 GB.
- GPU recomendadas: estaciones de trabajo NVIDIA (configuración dual-GPU admitida con `--gpu-mode peer`). No se especifica A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: no se detalla compatibilidad con tarjetas de consumo; solo se indica el requisito mínimo de 16 GB de VRAM.
- Opciones de despliegue: motor Basalt compilado desde el PR #2335 (aún no fusionado en `main`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato STQ.
- Latencia y throughput: 266 t/s en modo estructurado, 108 t/s en conversación y prosa, 3.039 t/s de prefill en dual-GPU; 0% de spill a NVMe.
- Almacenamiento: el repositorio ocupa 224,6 GB; el fichero de pesos, 108,51 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disposicion |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt | MoE de clase 300B (total no disponible) | No disponible | 2,750 bpw STQ, 108,51 GiB | Apache 2.0 | Pack para Basalt (PR #2335) |
| ERNIE-5.5-Flash-Preview MXFP4 | MoE de clase 300B (total no disponible) | No disponible | MXFP4, 155,27 GiB | Apache 2.0 | Pack oficial |
| ERNIE-5.5-Flash-Preview BF16 | MoE de clase 300B (total no disponible) | No disponible | BF16 | Apache 2.0 | Pesos oficiales de Baidu |
| DeepSeek / Hy4 | No disponible | No disponible | No disponible | No disponible | Mencionados solo como referencia arquitectónica |

La única comparación con datos concretos es de tamaño y fidelidad: la STQ es 46,8 GiB más pequeña que el MXFP4 (un 30,1%) y mantiene un ratio de perplejidad de 1,090×.

## Limitaciones y advertencias

- Requiere compilar el motor Basalt desde el PR #2335 (`ernie55` STQ-Trellis); no está soportado en la rama `main` upstream, por lo que no ejecuta de forma out-of-the-box.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base está etiquetado con `base_model_relation: quantized` y la información no detalla restricciones propias de Baidu sobre derivados.
- El rendimiento medido lo reporta el propio autor del pack; no hay evaluación independiente ni benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación inherente a un MoE grande; no se han publicado evaluaciones de seguridad ni de sesgo del modelo base en la información disponible.
- Idiomas declarados: inglés y chino, con la etiqueta genérica multilingüe; no hay datos de calidad para español.
- Longitud de contexto no disponible; las métricas reportadas sobre estabilidad en long-context se restringen a 36 conversaciones.
- La asignación de bits por experto y la calibración influyen en la calidad real; el propio autor advierte de que no deben compararse packs por `bpw` aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Autor: https://huggingface.co/florian862-art
- PR de integración en Basalt: https://github.com/jesdga95/basalt/pull/2335
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR relacionados: https://github.com/jesdga95/basalt/pull/1793 , https://github.com/jesdga95/basalt/pull/1887 , https://github.com/jesdga95/basalt/pull/2215 , https://github.com/jesdga95/basalt/pull/2422
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
- Donativos: https://ko-fi.com/florian862art
