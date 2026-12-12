# fMindstormer/tokcpu

## Resumen

`fMindstormer/tokcpu` es un artefacto experimental publicado en Hugging Face que utiliza el formato estándar de tokenizador de la librería `transformers` para ejecutar programas en lugar de procesar lenguaje. No contiene pesos neuronales ni una red neuronal: es un `tokenizer.json` cuyas reglas de fusión BPE codifican las transiciones de una máquina de Turing, de modo que cada ciclo de `encode` seguido de `decode` avanza un paso de computación sobre una cinta de texto.

El autor, fMindstormer, lo distribuye como demostración de que el pipeline de tokenización de Hugging Face es Turing completo cuando se diseña con cuidado: las 17.210 reglas de fusión del tokenizador raíz implementan un intérprete universal de Brainfuck, y el repositorio incluye subcarpetas con programas concretos compilados directamente en el tokenizador (saludos, alfabeto, ordenación por autómata celular, Rule 110, contador binario, castor ocupado de 4 estados).

Su relevancia es conceptual y educativa más que práctica: sirve para estudiar los límites del formato `tokenizer.json`, la equivalencia entre reglas de fusión y transiciones de estado, y las discrepancias de implementación entre tokenizadores de Python y JavaScript. No es un modelo de lenguaje y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (formato `tokenizer.json`) que codifica una máquina de Turing; sin red neuronal |
| Parametros totales | no disponible (no hay pesos; el artefacto son reglas de fusión y tokens añadidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la cinta es texto de longitud variable; los bucles Brainfuck anidan hasta 64 niveles) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; opera sobre un alfabeto de cinta con marcas Unicode) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (sin safetensors ni GGUF; sin `trust_remote_code`) |

## Arquitectura y entrenamiento

No hay entrenamiento. El artefacto se construye compilando las transiciones de una máquina de Turing en reglas de fusión BPE: exactamente un carácter de la cinta actúa como cabeza, y el modelo BPE contiene una fusión por cada par que esa cabeza puede formar con una celda. Al codificar, la cinta se divide en caracteres sueltos más un único token de dos caracteres; el id de ese token es la regla de la máquina, y el mismo id existe como token añadido cuyo texto es la salida de la regla, de modo que la decodificación aplica la transición. Una cabeza detenida no tiene fusiones y el bucle termina cuando la cinta deja de cambiar.

El tokenizador raíz es un intérprete universal de Brainfuck con 17.210 reglas de fusión. Las subcarpetas contienen máquinas especializadas con menos reglas: `hello`, `alphabet`, `grid` y `jumps` (24.173–38.265 reglas, un programa Brainfuck compilado en cada una), `increment` (16 reglas, suma uno a un binario), `4-state-busy-beaver` (24 reglas, se detiene a los 107 ticks con 13 unos), `binary-counter` (7 reglas), `sort` (704 reglas, autómata celular de bloques) y `rule110` / `rule110-ether` (29 y 146 reglas). La innovación técnica destacable es precisamente el uso de las reglas de fusión como tabla de transición y de los tokens añadidos como función de salida, sin código personalizado.

## Capacidades

- Ejecución de programas Brainfuck arbitrarios sobre una cinta de texto mediante ciclos repetidos de `encode`/`decode` (el ejemplo Hello World requiere 154.137 ticks).
- Interpretación de máquinas de Turing universales codificadas en reglas BPE.
- Ejecución de programas compilados específicos: saludo, alfabeto, rejilla, saltos, incremento binario, contador binario infinito, castor ocupado de 4 estados y autómata de ordenación por bloques.
- Simulación de autómatas celulares, incluido Rule 110 (Turing completo), con actualización de celdas cada dos ticks y crecimiento de la cinta por ambos extremos.
- Entrada de datos mediante el carácter `,` de Brainfuck, que lee el primer carácter de la entrada y devuelve 0 cuando se agota.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües en el sentido habitual: no es un modelo de lenguaje.

## Casos de uso

- Docencia sobre tokenizadores: permite mostrar en clase cómo las reglas de fusión BPE pueden interpretarse como una tabla de transición de estados y por qué el formato `tokenizer.json` es expresivo más allá del procesamiento de lenguaje.
- Investigación sobre Turing completitud de pipelines: sirve como caso de estudio reproducible para analizar qué se puede computar únicamente con `encode` y `decode` de la librería `transformers`.
- Pruebas de conformidad entre implementaciones: el release v1.0 documenta una discrepancia de tokenización entre Python y JavaScript, útil para validar la paridad de motores de tokenización en distintos lenguajes.
- Verificación de herramientas de tokenización: al tener un comportamiento determinista y verificable (por ejemplo, el castor ocupado debe detenerse a los 107 ticks con 13 unos), funciona como test de integración para librerías que cargan `tokenizer.json`.
- Demostraciones de autómatas celulares: las subcarpetas `rule110`, `rule110-ether` y `sort` permiten visualizar la evolución de un autómata celular paso a paso usando solo el tokenizador, sin dependencias adicionales.
- Experimentos sobre límites de los formatos de serialización: estudiar cuántas reglas de fusión admite el formato, cómo se comportan los tokens añadidos y qué restricciones impone el ecosistema Hugging Face a artefactos no neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio documenta únicamente métricas de ejecución de los propios programas: 154.137 ticks para Hello World con el intérprete universal, 8 ticks para el incremento de `1011` a `1100` y 107 ticks para el castor ocupado de 4 estados.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto es un fichero `tokenizer.json` que se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU de consumo y en entornos sin GPU, incluidos contenedores ligeros.
- Despliegue: `transformers` con `AutoTokenizer.from_pretrained`, descarga mediante `huggingface_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI, que están orientados a pesos neuronales.
- Latencia y throughput: dependen del número de ticks y del tamaño de la cinta; el intérprete universal necesita 154.137 ciclos para Hello World, por lo que el coste crece con la longitud del programa y de la cinta, no con un presupuesto de cómputo fijo.

## Comparativa con modelos similares

No disponible. No se conocen tokenizadores publicados que ejecuten máquinas de Turing mediante reglas de fusión, y no es comparable con modelos de lenguaje por tamaño, contexto ni rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no debe evaluarse con benchmarks como MMLU o HumanEval.
- El coste computacional es lineal en el número de ticks y puede ser elevado: el intérprete universal tarda 154.137 ciclos en Hello World.
- Los bucles Brainfuck anidan como máximo 64 niveles, lo que limita la complejidad de los programas ejecutables con el intérprete universal.
- Los autómatas de bloques (`sort`, `rule110`, `rule110-ether`) nunca detienen su cinta por sí mismos: el usuario debe decidir cuándo parar (el ordenador cuando la cinta se repite cada dos ticks, Rule 110 en cualquier momento).
- Existe una discrepancia documentada de tokenización entre Python y JavaScript en el release v1.0, lo que implica que los resultados pueden variar según la implementación del tokenizador.
- Licencia MIT: permite uso comercial y modificación, pero al no haber pesos ni modelo entrenado, la licencia solo cubre los ficheros del tokenizador y el código asociado.
- No hay datos sobre sesgos, alucinación o cobertura idiomática porque el artefacto no procesa lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fMindstormer/tokcpu
- Repositorio en GitHub (explicación completa, compilador y tests): https://github.com/fMindstormer/tokcpu
- Release v1.0 en GitHub (runner mínimo, resultados esperados, checksums y reproducción de la discrepancia Python/JavaScript): https://github.com/fMindstormer/tokcpu/releases/tag/v1.0
