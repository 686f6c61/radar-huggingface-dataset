# karwin7664/VX-P6-Uncensored-FITQ-5.1bpw

## Resumen
VX-P6-Uncensored-FITQ-5.1bpw es una cuantizacion GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibracion) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Alibaba. La publica el usuario karwin7664 bajo el ecosistema VoltaXceed, un motor de inferencia propio orientado a GPUs Volta (V100). El modelo base es un transformer MoE de aproximadamente 177.000 millones de parametros, y esta version concreta ocupa 82,73 GB en shards de GPU a 5,26 bits por peso, mas 28,80 GB de PLE en RAM.

El interes de esta ficha no esta tanto en el modelo base como en la receta de cuantizacion: FITQ-128 con tipos de tensor nativos en GGUF (58 a 63) que solo decodifica VoltaXceed, no llama.cpp estandar. El autor reporta una fidelidad cercana a Q8_0 con KL_mean de 0,00623 y un 98,4% de coincidencia en argmax sobre 307 posiciones de referencia, lo que la hace atractiva para desplegar un MoE grande en 96 GB de VRAM agregada (por ejemplo, seis V100 de 16 GB).

Es relevante ahora porque demuestra una via para servir modelos de casi 180.000 millones de parametros en hardware Volta de segunda mano, con decodificacion especulativa mediante un drafter `mtp.vxd` incluido. La contrapartida es la dependencia total de un motor no estandar y de un formato de pesos propietario, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.8-Flash-Next, tag `qwen4exp`) |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla menciona `128K f16 KV` para el tier 3.4bpw, sin confirmacion para este tier) |
| Tipos de cuantizacion | FITQ_T5 en gate/up/down, Q8_0 en proyecciones densas, BF16 en router, IQ4_NL en PLE; tipos GGUF nativos FITQ_T2..FITQ_T5 (58..63) |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 82,73 GB a 5,26 bpw + 28,80 GB PLE en RAM) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, del que no se detallan en la informacion disponible el numero de expertos, el ratio de activacion ni la composicion del dataset de entrenamiento. La variante Uncensored procede de orcarouter y elimina los filtros de rechazo del modelo original; no se especifica la metodologia exacta (fine-tuning, DPO u otra) ni el volumen de datos empleado.

La innovacion tecnica de esta publicacion es la cuantizacion FITQ-128: un esquema Hadamard-trellis sin imatrix (calibracion cero) que aplica FITQ_T5 a las matrices gate, up y down del MoE, conserva sin perdida las proyecciones densas en Q8_0 y mantiene el router en BF16 con SQNR de 27,95 dB. Incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificacion especulativa, compatible tambien con drafters auxiliares `4+1` del mismo autor. Los tipos de tensor FITQ solo los decodifica VoltaXceed (version >= 0.1.8, rama `feat/qfn-fitq-2p5-4p5`); llama.cpp upstream no los soporta.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen (no verificados de forma independiente en esta cuantizacion).
- Modo sin censura: el fine-tuning Uncensored elimina los rechazos por politicas de contenido.
- Decodificacion especulativa nativa mediante el drafter `mtp.vxd` incluido, con modo estricto sin relajacion (`--no-relax`).
- Servidor HTTP compatible con la API de OpenAI y con Ollama (`vx serve`).
- Compatibilidad con drafters auxiliares externos (`vx-p6-ko-dmtp`, `vx-p6-ko-dflash2-gen3`) via soporte Q8_0 de embeddings y cabeza en VoltaXceed.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue de un MoE de ~177 B en infraestructura Volta de segunda mano: seis V100 de 16 GB (96 GB) permiten mantener el modelo 100% en VRAM, lo que abarata el coste por token frente a clusters de A100/H100.
- Generacion de texto sin restricciones de contenido para investigacion en seguridad y alineacion: util para estudiar comportamientos del modelo sin capas de rechazo, en entornos controlados.
- Servicio de chat multilingue en ingles, coreano y chino: el modelo cubre los tres idiomas declarados y puede exponerse mediante el servidor compatible con OpenAI.
- Prototipado de pipelines de decodificacion especulativa: el drafter `mtp.vxd` incluido permite medir ganancias de throughput (81,09 tok/s con lote concurrente R=8 en 5x V100-16GB) y comparar con drafters auxiliares.
- Evaluacion de tecnicas de cuantizacion: la escalera de siete tiers FITQ del mismo autor facilita comparar fidelidad (KL frente a Q8_0) y requisitos de VRAM en un mismo modelo base.
- Fine-tuning o experimentacion sobre un modelo base Apache-2.0: la licencia permisiva permite derivados comerciales, aunque la cuantizacion concreta exige VoltaXceed para inferencia.

## Benchmarks y rendimiento
Los datos publicados por el autor miden fidelidad de cuantizacion frente a Q8_0 sobre 307 posiciones, no rendimiento en tareas estandar.

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,00623 |
| KL_med vs Q8_0 | 0,00006 |
| Coincidencia argmax | 302/307 (98,4%) |
| SQNR del router BF16 | 27,95 dB |
| Throughput 5x V100-16GB, R=8 | 81,09 tok/s |
| Tasa de acierto de expertos en VRAM | 99,1% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM recomendada: 96 GB (6x V100-16GB o 3x/4x V100-32GB) para residencia total en GPU.
- Configuracion con offload ligero a RAM: 5x V100-16GB (80 GB VRAM) mas parte del PLE en RAM.
- El PLE IQ4_NL (28,80 GB) reside en RAM del sistema; prever al menos 32 GB de RAM adicional.
- GPUs consumer: no cabe en ninguna consumer actual (RTX 4090 tiene 24 GB); el modelo esta disenado para V100.
- Motor de inferencia obligatorio: VoltaXceed >= 0.1.8; llama.cpp estandar no soporta los tipos FITQ.
- Despliegue: CLI `vx chat` y servidor `vx serve` (compatible OpenAI/Ollama); no se mencionan vLLM, TGI ni Ollama nativo.
- Throughput medido: 81,09 tok/s con lote concurrente R=8 en 5x V100-16GB con offload ligero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-5.1bpw | ~177 B (MoE) | no disponible | GGUF FITQ (VoltaXceed) | Apache-2.0 | 82,73 GB, KL_mean 0,00623 |
| VX-P6-Uncensored-FITQ-3.4bpw (mismo autor) | ~177 B (MoE) | no disponible | GGUF FITQ | Apache-2.0 | 55,04 GB, KL_mean 0,01124, recomendado para 64 GB |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (mismo autor) | ~177 B (MoE) | no disponible | GGUF estandar | Apache-2.0 | 70,6 GB, compatible con llama.cpp, KL_mean 0,00743 |
| Qwen3.8-Flash-Next (base) | ~177 B (MoE) | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias
- Dependencia total de VoltaXceed: los tipos FITQ (58..63) no los decodifica llama.cpp upstream, lo que rompe la portabilidad habitual de GGUF.
- Modelo sin censura: puede generar contenido ofensivo, ilegal o peligroso; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente al modelo base Qwen y agravado por la cuantizacion a 5,26 bpw, aunque el autor reporta fidelidad alta frente a Q8_0.
- Solo tres idiomas declarados (en, ko, zh); el rendimiento en castellano no esta documentado.
- Longitud de contexto no confirmada para este tier; la referencia a 128K aparece solo para el tier 3.4bpw.
- El modelo base Uncensored no ha sido auditado de forma independiente; los benchmarks de fidelidad son autoinformados por el autor.
- Requiere hardware Volta especifico (V100); no hay soporte documentado para Ampere, Hopper o Ada.
- Licencia Apache-2.0 permite uso comercial, pero la viabilidad practica depende del motor VoltaXceed, tambien Apache-2.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
