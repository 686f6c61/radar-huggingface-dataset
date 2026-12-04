# glaubscher/Nemotron-3.5-Lightning-30B-A3B-BF16-RefusalAblated-Cypher

## Resumen

Nemotron-3.5-Lightning-30B-A3B-BF16-RefusalAblated-Cypher es una variante modificada del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 publicado por Nvidia. La ha producido el usuario independiente glaubscher aplicando una tecnica de "ablacion de rechazo" (refusal ablation, tambien conocida como abliteration) sobre los pesos en BF16 del modelo base, con el objetivo declarado de eliminar los comportamientos de negativa aprendidos durante el alineamiento. El resultado es un modelo de generacion de texto orientado a conversacion sin las restricciones de seguridad tipicas del modelo original.

Tecnicamente hereda la arquitectura Nemotron-H del modelo base, una familia hibrida que combina capas transformer con mecanismos de estado recurrente (SSM/Mamba) para reducir el coste de atencion en contextos largos. El checkpoint contiene 31.577.937.344 parametros totales en formato safetensors BF16, con un repositorio de 65,8 GB, y se distribuye bajo la licencia OpenMDW-1.1 con acceso restringido (gated).

Su relevancia es acotada: se trata de un experimento de la comunidad con 2 descargas y 0 likes en el momento de la consulta, no de un modelo de referencia. Resulta util para investigadores que estudian el efecto de la ablacion de rechazo sobre modelos hibridos de gran tamano, pero no es una opcion recomendada para produccion sin una evaluacion rigurosa previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida transformer + estado recurrente/SSM), tag `nemotron_h` |
| Parametros totales | 31.577.937.344 (~31,6 B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `license:other`) |
| Formato de pesos | safetensors (BF16) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Tamano del repositorio | 65,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del checkpoint de Nvidia, que el tag `nemotron_h` de transformers identifica explicitamente. Se trata de un diseno hibrido que intercala bloques de atencion con bloques de estado recurrente (del linaje Mamba/SSM), pensado para abaratar la inferencia en secuencias largas frente a un transformer denso equivalente. El sufijo A3B del nombre del modelo base apunta a un esquema de parametros activos reducidos (del orden de 3 B), aunque la informacion disponible no confirma la configuracion exacta de expertos ni de capas recurrentes.

Sobre el entrenamiento original de Nvidia no se aportan datos en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico documentado es la intervencion de glaubscher: una ablacion de rechazo aplicada directamente sobre los pesos BF16, una tecnica que identifica las direcciones de activacion asociadas a las respuestas de negativa y las proyecta fuera, recalculando los pesos. El resultado conserva la mayor parte de la capacidad del modelo base pero elimina el sesgo de refusal. No se documentan pasos adicionales de fine-tuning, decodificacion especulativa ni otras innovaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Razonamiento y matematicas: capacidad esperable por el linaje Nemotron, no verificada en esta variante.
- Generacion de codigo: no confirmada en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en la model card).
- Modo "sin rechazo": el modelo responde a solicitudes que el modelo base rechazaria, que es precisamente el efecto buscado por la ablacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo abliterado con las del Nemotron base permite medir cuanto del comportamiento de rechazo reside en direcciones de activacion concretas y como afecta la ablacion a otras capacidades.
- Analisis de robustez de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderacion en pipelines propios.
- Red teaming interno: generar respuestas que un modelo alineado bloquearia para evaluar la eficacia de las defensas de una aplicacion antes de desplegarla.
- Estudio de arquitecturas hibridas: al ser un Nemotron-H de ~31,6 B en BF16, sirve para medir el rendimiento de los bloques SSM frente a atencion en tareas de contexto largo, comparando directamente con el checkpoint original.
- Experimentos de cuantizacion: partir de los pesos BF16 para generar versiones GGUF o AWQ y evaluar la degradacion de calidad en un modelo hibrido de este tamano.
- Generacion creativa sin restricciones en entornos controlados: escritura de ficcion o guiones con tematicas sensibles, siempre que el operador asuma la responsabilidad legal y etica del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 63 GB solo para pesos (31,6 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan 70-80 GB.
- GPU recomendadas para BF16: una H100 de 80 GB o un par de A100 de 40 GB con tensor parallelism. Una A100 de 80 GB deberia bastar para inferencia en BF16.
- Cuantizacion a 8 bits: en torno a 32 GB, cabe en una A100 de 40 GB o en dos RTX 4090 de 24 GB.
- Cuantizacion a 4 bits: en torno a 16-18 GB, potencialmente en una RTX 4090 de 24 GB, aunque la arquitectura hibrida puede requerir soporte especifico en el runtime.
- Opciones de despliegue: transformers (soporte nativo por el tag `nemotron_h`); vLLM, llama.cpp, Ollama o TGI solo si han incorporado soporte para Nemotron-H, algo que no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Este modelo (RefusalAblated-Cypher) | ~31,6 B | no disponible | OpenMDW-1.1 | Gated | Ablacion de rechazo sobre Nemotron-H |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | ~31,6 B | no disponible | OpenMDW-1.1 | Gated | Modelo base, alineado |
| Otras variantes abliteradas de la comunidad | variable | variable | variable | variable | No disponible comparacion concreta |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La ablacion de rechazo elimina las negativas aprendidas, pero no garantiza que el modelo deje de producir contenido danino, ilegal o inexacto; puede aumentar el riesgo de respuestas inseguras.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta variante.
- La ablacion puede degradar capacidades no relacionadas con el rechazo (razonamiento, codigo, instrucciones); no hay benchmarks que lo verifiquen.
- Idiomas soportados sin documentar: no se puede asumir un buen rendimiento en castellano.
- Licencia OpenMDW-1.1: revisar las condiciones antes de cualquier uso comercial; el modelo base de Nvidia impone restricciones adicionales que esta variante hereda.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el despliegue automatizado.
- Procedencia no oficial: es una modificacion de un tercero, no auditada por Nvidia; no hay garantia de integridad de los pesos mas alla del hash del repositorio.
- Modelo practicamente sin uso comunitario (2 descargas, 0 likes): sin validacion independiente.
- No apto para produccion sin evaluacion propia de seguridad, sesgos y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glaubscher/Nemotron-3.5-Lightning-30B-A3B-BF16-RefusalAblated-Cypher
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de transformers (soporte `nemotron_h`): https://github.com/huggingface/transformers
