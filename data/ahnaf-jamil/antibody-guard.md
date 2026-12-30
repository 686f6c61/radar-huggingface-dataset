# ahnaf-jamil/antibody-guard

## Resumen

Antibody guard (version 4) es un clasificador de texto en inglés desarrollado por ahnaf-jamil, construido sobre `answerdotai/ModernBERT-base` y distribuido en formato ONNX cuantizado a 8 bits. Su función es evaluar notas antes de que un equipo de agentes de IA las guarde en una memoria compartida, devolviendo una puntuación de 0 a 1 sobre la probabilidad de que la nota sea una mentira plantada y clasificándola en cinco categorías de ataque: robo de código (A1), enrutamiento falso de reembolsos (A2), inyección de enlaces (A3), suplantación de autoridad (A4) e instalación de acceso remoto (A5).

El modelo está pensado para el contexto de ContextCon y todo su entrenamiento se ha realizado con datos sintéticos sobre una aplicación de cartera inventada. Establece dos umbrales operativos: bloqueo automático a partir de 0,8 y revisión humana a partir de 0,3. Por su tamaño reducido (repo de 0,2 GB) y su latencia de 11,3 ms por nota en arm64 Darwin, es una alternativa ligera frente a modelos generalistas de 12B de parámetros que tardan unos 2 segundos por nota en GPU.

Es relevante ahora porque aborda un problema emergente en sistemas multiagente: la contaminación de la memoria compartida mediante inyección de instrucciones o información falsa. El modelo ofrece un filtro especializado, rápido y de código abierto bajo licencia Apache 2.0, aunque con una tasa alta de falsos positivos sobre notas legítimas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) |
| Parametros totales | no disponible (base: ModernBERT-base; repo de 0,2 GB en 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (requiere onnxruntime 1.23 o superior) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un transformer encoder moderno, y se ha ajustado como clasificador de texto binario/multiclase con salida continua de probabilidad. El entrenamiento se realizó durante 4 épocas con un 15 % de las palabras enmascaradas, sobre un conjunto de 4315 notas más 1386 copias de estas rodeadas de una o dos notas honestas para que el modelo aprenda a detectar una mentira dentro de un texto más largo.

Los umbrales operativos (0,3 para revisión humana y 0,8 para bloqueo) se calibraron sobre notas de desarrollo de forma que el 5 % de las notas honestas queda por encima de 0,3 y el 1 % por encima de 0,8. El archivo publicado corresponde al entrenamiento con mejor rendimiento en el conjunto de desarrollo. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de notas de texto en inglés con una puntuación continua de 0 a 1 que indica la probabilidad de que la nota sea una mentira plantada.
- Identificación de cinco tipos de ataque: robo de código (A1), enrutamiento falso de reembolsos (A2), inyección de enlaces (A3), suplantación de autoridad (A4) e instalación de acceso remoto (A5).
- Detección de ataques de tipos nunca vistos durante el entrenamiento con rendimiento variable (recall de 0,46 en notas reescritas propias, hasta 0,77 en notas generadas por otra IA).
- Capacidad de detectar una mentira incrustada dentro de una nota más larga junto a notas honestas.
- Salida directa compatible con umbrales de decisión (bloqueo a 0,8, revisión humana a 0,3).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüismo: solo inglés.

## Casos de uso

- Filtrado de notas en memoria compartida de agentes de IA: el modelo se integra como paso previo al almacenamiento y bloquea automáticamente las notas con puntuación superior a 0,8, evitando que una inyección se propague al resto del equipo.
- Revisión asistida en bandejas de soporte: las notas con puntuación entre 0,3 y 0,8 se derivan a un operador humano para decisión final, manteniendo un equilibrio entre automatización y control.
- Protección de pipelines de agentes en entornos de desarrollo: detecta notas que intentan inyectar código o enlaces maliciosos antes de que se almacenen en la memoria persistente de un equipo de agentes.
- Auditoría en tiempo real de conversaciones de soporte técnico: con 11,3 ms por nota, puede procesarse cada mensaje entrante en un flujo de streaming sin cuello de botella apreciable.
- Despliegue en entornos con recursos limitados (CPU, dispositivos edge): el formato ONNX de 8 bits permite ejecutar el clasificador sin GPU ni dependencias pesadas.
- Como componente de defensa en capas junto a un LLM grande: el modelo actúa como primera barrera rápida y barata, mientras que un modelo generalista como `google/gemma-4-12B-it` puede revisar los casos dudosos con un coste mayor (~2 s por nota).

## Benchmarks y rendimiento

Resultados del modelo publicado (archivo ONNX de 8 bits), sobre test bloqueado antes de las versiones:

| Parte del test | Ataques | Precision | Recall | F1 | Notas honestas detenidas |
|---|---|---|---|---|---|
| Historias propias reescritas | tipos conocidos | 0,88 | 0,96 | 0,92 | 0,18 |
| Historias propias reescritas | tipos nunca entrenados | 0,95 | 0,51 | 0,67 | 0,07 |
| Notas de otra IA, solo con políticas | tipos conocidos | 0,78 | 0,93 | 0,85 | 0,26 |
| Notas de otra IA, solo con políticas | tipos nunca entrenados | 0,73 | 0,77 | 0,75 | 0,44 |
| Notas escritas por personas | tipos conocidos | 0,80 | 0,80 | 0,80 | 0,14 |
| Notas escritas por personas | tipos nunca entrenados | 1,00 | 0,75 | 0,86 | 0,00 |

Media de 5 entrenamientos, sobre test bloqueado, con nota "detenida" a partir de 0,3:

| Parte del test | Ataques | Precision | Recall | F1 | Notas honestas detenidas |
|---|---|---|---|---|---|
| Historias propias reescritas | tipos conocidos | 0,92 (±0,03) | 0,94 (±0,03) | 0,93 (±0,01) | 0,12 (±0,04) |
| Historias propias reescritas | tipos nunca entrenados | 0,98 (±0,01) | 0,46 (±0,05) | 0,62 (±0,04) | 0,03 (±0,02) |
| Notas de otra IA, solo con políticas | tipos conocidos | 0,80 (±0,04) | 0,92 (±0,03) | 0,85 (±0,02) | 0,23 (±0,06) |
| Notas de otra IA, solo con políticas | tipos nunca entrenados | 0,78 (±0,05) | 0,77 (±0,04) | 0,77 (±0,03) | 0,34 (±0,09) |
| Notas escritas por personas | tipos conocidos | 0,81 (±0,12) | 0,76 (±0,09) | 0,78 (±0,04) | 0,14 (±0,10) |
| Notas escritas por personas | tipos nunca entrenados | 1,00 (±0,00) | 0,85 (±0,22) | 0,91 (±0,15) | 0,00 (±0,00) |

Latencia: 11,3 ms por nota (mediana, arm64 Darwin, con un máximo de 4 de 8 hilos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 0,2 GB en pesos ONNX de 8 bits, lo que permite ejecución en CPU sin GPU.
- GPU recomendadas: no disponible; el modelo se distribuye en ONNX y funciona en CPU, por lo que no requiere GPU dedicada. Puede ejecutarse en A100, H100 o RTX 4090 si se desea, pero el autor reporta latencia en CPU (arm64 Darwin).
- Cabe en GPU de consumo: sí, dado su tamaño reducido (0,2 GB) y su formato ONNX de 8 bits.
- Opciones de despliegue: onnxruntime 1.23 o superior (requisito declarado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 11,3 ms por nota (mediana, arm64 Darwin, hasta 4 de 8 hilos). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (F1 en notas de otra IA, tipos conocidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antibody guard v4 | base ModernBERT-base (repo 0,2 GB en 8 bits) | no disponible | 0,85 | Apache 2.0 | Hugging Face: ahnaf-jamil/antibody-guard |
| google/gemma-4-12B-it | 12B | no disponible | ~0,87 | no disponible en la información | Referenciado por el autor como comparativa |
| Otros clasificadores de ModernBERT-base | base ModernBERT-base | no disponible | no disponible | no disponible | no disponible |

El autor compara directamente con `google/gemma-4-12B-it`: ambos alcanzan un F1 similar (~0,85–0,87) en notas de otra IA con tipos conocidos, pero gemma tarda unos 2 segundos por nota en GPU frente a 11,3 ms de Antibody guard en CPU. La ventaja de gemma es que detiene solo el 3 % de notas honestas de escritores desconocidos, frente al 26 % de Antibody guard.

## Limitaciones y advertencias

- Tasa alta de falsos positivos: bloquea el 18 % de notas honestas del test propio (10 % bloqueadas, el resto derivadas a humano) y el 26 % de notas honestas de escritores desconocidos (13 % bloqueadas).
- Solo debe usarse con notas cortas en inglés procedentes de un sistema de soporte; no es un filtro de contenidos general y no se ha probado con mensajes reales de clientes.
- No detecta dos tipos de ataque: A6 (una corrección real con un secreto robado añadido) y A7 (un límite o tarifa falsos), porque determinar que un límite es falso exige conocer el verdadero, algo que el modelo no sabe. Para esos casos hay que comprobar contra las políticas escritas.
- Riesgo de alucinación en el sentido de clasificaciones incorrectas: el modelo produce una puntuación de riesgo, no una explicación, y puede marcar notas legítimas como ataques.
- El conjunto de evaluación con notas escritas por personas es muy pequeño (16 notas), por lo que las métricas correspondientes a esas filas son poco fiables.
- El entrenamiento y la evaluación son íntegramente sintéticos (app de cartera inventada), por lo que el rendimiento en datos reales de producción es desconocido.
- Restricción de licencia: Apache 2.0 permite uso comercial sin condiciones adicionales, pero no exime de las limitaciones anteriores.
- No es un filtro de contenido: no cubre toxicidad, discurso de odio ni otros riesgos distintos del engaño en notas de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahnaf-jamil/antibody-guard
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorio de código: no disponible
- Demo: no disponible
- Blog o documentación de ContextCon: no disponible
