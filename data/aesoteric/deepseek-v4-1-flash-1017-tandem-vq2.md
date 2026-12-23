# aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2

## Resumen

DeepSeek-V4.1-Flash-1017-Tandem-VQ2 es una cuantizacion de 2 bits en formato VQ2 (vector-quantized) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a generacion de texto, con pesos densos modificados mediante tecnicas de abliteration (`pqhaz` / `OBLITERATUS`) para eliminar los mecanismos de rechazo del modelo original y obtener una variante sin censura.

El paquete esta disenado para inferencia local en GPU NVIDIA de gama profesional y de consumo (Ampere `sm_86`, Hopper `sm_90`, Blackwell `sm_100` y `sm_120`), combinando un diseno de expertos cuantizados en 2 bits con planos de expertos transmitidos desde RAM del sistema y decodificacion especulativa DFly2. El repositorio ocupa 313,6 GB en disco (el autor indica ~292 GiB), con aproximadamente 132 GiB de planos de expertos VQ2 que pueden fijarse en RAM del host.

Su relevancia actual radica en que permite ejecutar un modelo de la familia DeepSeek-V4.1 en hardware local con 192+ GiB de RAM y una GPU de 96 GiB (por ejemplo, RTX PRO 6000 o H200), con soporte de contexto de hasta 1M tokens mediante cache KV paginada unificada en el runtime `aesoteric-labs/tandem`. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cuantizacion vectorial VQ2 de 2 bits en los expertos; pesos densos en 8 bits / FP8 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con cache KV paginada en el runtime Tandem; el ejemplo de despliegue usa `MAX_LEN=262144` |
| Tipos de cuantizacion | VQ2 (vector quantization de 2 bits) en expertos; pesos densos en 8 bits / FP8; el checkpoint alternativo 1214 usa STQ a 2,7 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 313,6 GB; ~292 GiB segun el autor) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer con arquitectura MoE de la familia DeepSeek. Esta version concreta no reentrena el modelo: aplica una cuantizacion vectorial VQ2 de 2 bits a los planos de expertos y una abliteration (`pqhaz` / `OBLITERATUS`) sobre los shards densos. El runtime `aesoteric-labs/tandem` gestiona la carga de expertos desde RAM del host o desde disco (`ENGRAM=files` o `ENGRAM=ram`), emplea cache KV paginada unificada y soporta decodificacion especulativa DFly2 (`SPEC_METHOD=dfly2`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card no documenta innovaciones de atencion (MLA, atencion lineal, etc.) mas alla de la mencion generica a la cache KV paginada del runtime.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base DeepSeek-V4.1-Flash; no se detallan en la model card).
- Soporte de tool calling y function calling en la API alojada `DeepSeek-V4.1-Flash-1214-aeso` (entrada de imagen y tool calling); no se confirma explicitamente para esta cuantizacion local.
- Soporte de agentes y razonamiento multi-paso: la API alojada se integra con Claude Code, Codex, OpenCode, Pi y Hermes Agent mediante `npx @aesoteric/setup`.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo sin censura: los pesos densos han sido sometidos a abliteration para eliminar rechazos.
- Contexto largo: hasta 1M tokens con el runtime Tandem en configuracion H200.
- Decodificacion especulativa DFly2 para reducir latencia.

## Casos de uso

- Inferencia local de un modelo frontier en una sola GPU profesional: con una RTX PRO 6000 de 96 GiB y 192+ GiB de RAM se puede servir el modelo con `BASE_GB=56 KV_GB=8 MAX_LEN=262144 NUM_SEQS=16`, adecuado para equipos que no quieren depender de APIs externas.
- Procesamiento de documentos largos: el soporte de hasta 1M tokens de contexto permite analizar libros completos, bases de codigo o historiales extensos en una sola pasada sin trocear el contenido.
- Generacion de codigo asistida en local: la API compatible con OpenAI permite conectar el modelo a editores y agentes (Claude Code, Codex, OpenCode) para autocompletado y refactorizacion sin enviar codigo a la nube.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, util para analisis de sesgos y evaluacion de riesgos.
- Despliegue en estaciones de trabajo con multiples GPU de gama media: el ejemplo `3x RTX A6000` (`sm_86`) del runtime Tandem permite servir el modelo en configuraciones de 3 GPU consumer/profesional.
- Experimentacion con cuantizacion vectorial: el formato VQ2 y el runtime Tandem sirven como banco de pruebas para evaluar la perdida de calidad de una cuantizacion de 2 bits frente al modelo base en FP8/8 bits.
- Servicio de chat con retencion cero de datos: la API alojada `DeepSeek-V4.1-Flash-1214-aeso` ofrece Zero Data Retention a 0,32 USD/M de entrada y 1,31 USD/M de salida, adecuada para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: ~292 GiB (~314 GB) en SSD NVMe rapido; las tablas Engram pueden transmitirse desde disco (`ENGRAM=files`) o cargarse en RAM (`ENGRAM=ram`).
- RAM del sistema: 192+ GiB recomendados para fijar los ~132 GiB de planos de expertos VQ2; en hosts con menos RAM se puede limitar con `RAM_GB=<n>`.
- GPU: NVIDIA Ampere (`sm_86`), Hopper (`sm_90`) o Blackwell (`sm_100` / `sm_120`).
- Configuracion de ejemplo: 1x RTX PRO 6000 (96 GiB, `sm_120`) + 192+ GiB RAM con `FP4_TOP=0 BASE_GB=56 KV_GB=8 ENGRAM=files MAX_LEN=262144 NUM_SEQS=16 STEP_T=32`.
- Configuracion de contexto completo: 1x H200 (1M de contexto) segun el README de Tandem.
- Configuracion multi-GPU: 3x RTX A6000 (`sm_86`).
- Despliegue: runtime propietario `aesoteric-labs/tandem` (imagen Docker `aesoteric/tandem:latest`) con API compatible con OpenAI; no se mencionan vLLM, llama.cpp ni Ollama, aunque la etiqueta `vllm` aparece en los tags del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Tandem-VQ2 (este) | no disponible | hasta 1M (runtime Tandem) | VQ2 2 bits + densos 8 bits/FP8 | MIT | Hugging Face, 163 descargas |
| DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | no disponible | hasta 1M (API alojada) | STQ 2,7 bpw | MIT (base) | Hugging Face + API alojada |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | pesos originales | MIT | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash`) |

No se dispone de datos de rendimiento ni de parametros verificados para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: puede generar contenido danino, ilegal o sesgado sin filtros, lo que exige controles adicionales en produccion.
- La cuantizacion VQ2 de 2 bits en los expertos implica una perdida de calidad frente al modelo base en FP8/8 bits; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (313,6 GB).
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- El despliegue depende de un runtime especifico (`aesoteric-labs/tandem`) con requisitos de hardware elevados (192+ GiB de RAM y GPU de 96 GiB para el ejemplo principal); no es compatible con stacks estandar como llama.cpp u Ollama segun la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de benchmarks que permitan acotarlo.
- La licencia MIT del modelo base se hereda, pero el uso comercial de una variante abliterated puede tener implicaciones legales y de responsabilidad que el autor no aborda.
- El checkpoint `1017` esta marcado como obsoleto por el propio autor, que recomienda el `1214` STQ con el runtime `basalt`.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2
- Checkpoint alternativo 1214: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Runtime Tandem (aesoteric-labs): https://github.com/aesoteric-labs/tandem
- Runtime Tandem (ewhacc): https://github.com/ewhacc/tandem
- Runtime Basalt: https://github.com/aesoteric-labs/basalt
- API alojada: https://app.aesoteric.ai
- Documentacion de la API: https://docs.aesoteric.ai
