# 13lackyuuki/Scaffophore-V1

## Resumen

Scaffophore-V1 es un generador condicional de fragmentos moleculares orientado al diseno de farmacos basado en fragmentos (FBDD) y a la tecnica de scaffold hopping. Lo desarrolla el usuario 13lackyuuki y se publica bajo licencia MIT con pesos en formato safetensors. El modelo no es un LLM de proposito general: es un modelo de lenguaje quimico que trabaja sobre representaciones SELFIES de fragmentos, con un vocabulario de solo 33 tokens y una longitud maxima de 48 tokens SELFIES por fragmento.

El modelo se distribuye en dos escalas, `lite` y `standard`, ambas con una arquitectura transformer con un modulo adaptador de 16 y 32 dimensiones respectivamente. Se ha entrenado sobre ChEMBL completo y el subconjunto drug-like de ZINC20 (aunque el manifiesto reporta 0 parentes de ZINC20, por lo que en la practica el corpus efectivo es ChEMBL), con un filtro de peso molecular maximo de 550 Da y un maximo de 18 atomos pesados por fragmento objetivo.

Su relevancia actual reside en que cubre una tarea muy especifica del descubrimiento de farmacos: proponer fragmentos quimicamente validos condicionados a un contexto (scaffold de partida o restricciones), lo que permite explorar el espacio quimico de forma dirigida sin generar moleculas completas. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador condicional (width, n_layers, n_heads y ff_width variables por escala) |
| Parametros totales | no disponible (no se publica el recuento; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 tokens SELFIES por fragmento (max_selfies_tokens) |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/fp16 presumiblemente, sin confirmar) |
| Idiomas soportados | no disponible (modelo quimico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Escalas publicadas:

| Escala | width | n_layers | n_heads | ff_width | adapter_width |
|---|---:|---:|---:|---:|---:|
| lite | 256 | 4 | 4 | 1024 | 16 |
| standard | 512 | 6 | 8 | 2048 | 32 |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de pequeno tamano que genera fragmentos moleculares codificados en SELFIES, un formato de representacion quimica que garantiza la validez sintactica de la cadena generada. La condicionalidad se implementa mediante un modulo adaptador (`adapter_width` de 16 o 32) que inyecta el contexto de scaffold o las restricciones de diseno. El vocabulario es de 33 tokens y la secuencia maxima es de 48 tokens, lo que acota estrictamente el tamano de los fragmentos generados (maximo 18 atomos pesados).

El entrenamiento se realizo sobre un corpus derivado de ChEMBL completo y del subconjunto drug-like de ZINC20, con un filtro de peso molecular maximo de 550 Da. El manifiesto reporta 2.379.454 moleculas parentales, todas procedentes de ChEMBL (ZINC20 aporta 0 parentes en el manifiesto final). Los splits son 2.677.924 ejemplos de entrenamiento, 337.598 de validacion y 324.772 de test, con un total de 3.340.294 ejemplos. El dataset registra 625.474 fallos de reconstruccion, un dato relevante para interpretar la calidad del corpus. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion; el objetivo es un modelado de lenguaje condicional supervisado.

## Capacidades

- Generacion condicional de fragmentos moleculares en formato SELFIES, garantizando validez sintactica por construccion del formato.
- Scaffold hopping: propuesta de fragmentos alternativos dado un scaffold de referencia, util para reemplazar motivos quimicos problematicos.
- Diseno de farmacos basado en fragmentos (FBDD): generacion de fragmentos con restricciones de tamano (maximo 18 atomos pesados) y peso molecular (maximo 550 Da).
- Modelado de lenguaje quimico con vocabulario reducido (33 tokens) y contexto corto (48 tokens), orientado a fragmentos y no a moleculas completas.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un LLM de agentes.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de generacion de moleculas completas ni de propiedades ADMET.

## Casos de uso

- Scaffold hopping en optimizacion de leads: dado un scaffold con problemas de patente o toxicidad, el modelo propone fragmentos alternativos quimicamente validos que preservan el contexto, reduciendo el espacio de busqueda frente a una enumeracion exhaustiva.
- Enriquecimiento de librerias de fragmentos para cribado: generacion de fragmentos drug-like (hasta 18 atomos pesados) para ampliar librerias internas antes de un cribado biofisico, con la ventaja de que SELFIES evita cadenas invalidas.
- Exploracion de espacio quimico en FBDD: partiendo de un fragmento hit, el modelo sugiere variantes para estudiar relaciones estructura-actividad de forma dirigida, con un coste computacional muy bajo dado el tamano del modelo.
- Generacion de candidatos en pipelines de diseno generativo: integracion como modulo de propuesta de fragmentos dentro de un flujo mayor (filtrado por docking, QSAR o reglas de Lipinski) donde el modelo aporta diversidad estructural.
- Prototipado rapido en investigacion academica: el modelo cabe en cualquier GPU consumer y se puede ejecutar en local para experimentar con generacion condicional de fragmentos sin infraestructura dedicada.
- Generacion de datos sinteticos para entrenar o aumentar modelos quimicos: produccion de fragmentos validos etiquetados por contexto para aumentar corpora de entrenamiento de modelos downstream.
- Docencia y demostraciones de modelos de lenguaje quimico: ejemplo compacto de transformer condicional sobre SELFIES para ilustrar pipeline de tokenizacion, entrenamiento y evaluacion con NLL y perplejidad.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de test):

| Escala | Test NLL | Test Perplexity | Test Token Acc | SHA-256 |
|---|---:|---:|---:|---|
| lite | 0,7382 | 2,0922 | 0,7436 | 2a46cb87... |
| standard | 0,8131 | 2,2550 | 0,7039 | d87edeb1... |

No se han publicado resultados de benchmarks estandar de quimica (validez, novedad, diversidad, QED, docking) en la informacion disponible. Llama la atencion que la escala `standard`, con mas capacidad, obtiene peor NLL y perplejidad que `lite` en test, lo que sugiere sobreajuste o un problema de regularizacion en la escala mayor.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 0,2 GB de repo para ambas escalas, la inferencia cabe holgadamente en cualquier GPU consumer con 2-4 GB de VRAM, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; una GTX 1650 o una iGPU reciente es suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas portatiles de gama baja.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM estandar y usa un vocabulario quimico propio).
- Latencia y throughput: no disponibles. Por el tamano (4-6 capas, width 256-512) se espera latencia de milisegundos por fragmento en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, en el espacio de generacion de fragmentos y scaffold hopping existen aproximaciones basadas en RNN, VAE y transformers sobre SMILES/SELFIES, pero no se aportan datos de rendimiento de alternativas en esta ficha para no inventar cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Scaffophore-V1 (lite) | no disponible | 48 tokens SELFIES | MIT | Hugging Face |
| Scaffophore-V1 (standard) | no disponible | 48 tokens SELFIES | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Corpus efectivo limitado a ChEMBL: el manifiesto reporta 0 parentes de ZINC20 pese a anunciarlo en la model card, por lo que la diversidad quimica puede ser menor de lo esperado.
- 625.474 fallos de reconstruccion en el dataset, lo que puede introducir ruido en la distribucion aprendida y afectar a la calidad de los fragmentos generados.
- La escala `standard` rinde peor que `lite` en test (NLL 0,8131 frente a 0,7382), senal de posible sobreajuste; conviene validar ambas escalas en el caso de uso concreto.
- Contexto muy corto (48 tokens SELFIES) y vocabulario de 33 tokens: no apta para moleculas completas grandes ni para prompts en lenguaje natural.
- No hay benchmarks de validez, novedad, diversidad ni docking publicados; el rendimiento quimico real no esta verificado de forma independiente.
- No se documentan sesgos, pero al entrenar solo con ChEMBL el modelo hereda los sesgos de cobertura de la literatura y las patentes, favoreciendo quimiotipos sobrerrepresentados.
- Riesgo de generar fragmentos sintacticamente validos pero quimicamente poco plausibles o no sintetizables; requiere filtrado posterior (reglas de sintetizabilidad, PAINS, docking).
- Licencia MIT permite uso comercial, pero la procedencia de los datos de ChEMBL y las condiciones de uso de dicha base deben revisarse por separado.
- Sin descargas ni validacion de la comunidad: modelo reciente y sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/13lackyuuki/Scaffophore-V1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
