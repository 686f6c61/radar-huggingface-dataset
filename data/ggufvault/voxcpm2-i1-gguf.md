# ggufvault/VoxCPM2-i1-GGUF

## Resumen

VoxCPM2-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base openbmb/VoxCPM2, publicado por ggufvault. Aunque la etiqueta de pipeline del Hub es text-generation, la model card describe el modelo base como un sistema de síntesis de voz (TTS) con clonación de voz y diseño de voz, basado en difusión y con soporte multilingüe. La cuantización la realiza el tercero ggufvault usando llama.cpp con calibración iMatrix, no el autor original del modelo.

El interés de esta ficha radica en que ofrece el modelo base en formato GGUF ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con archivos muy compactos (entre 0,75 GB y 0,91 GB), lo que permite desplegarlo en máquinas de consumo. Hay una discrepancia de metadatos que conviene señalar: el Hub informa de 1.471.744.128 parámetros en los pesos completos (~1,47 B), mientras que la model card afirma 2.29B parámetros para el modelo base.

La licencia es Apache 2.0, lo que facilita el uso comercial según los términos de esa licencia. El modelo soporta ocho idiomas declarados (chino, inglés, árabe, birmano, danés, neerlandés, finés y francés).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card cita "diffusion" y "audio" en los tags; no detalla la topología interna) |
| Parámetros totales | 1.471.744.128 según metadatos del Hub; la model card indica 2.29B (dato contradictorio) |
| Parámetros activos | No aplica (no se declara MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los comandos de ejemplo de la model card; no se especifica como límite oficial del modelo base) |
| Tipos de cuantización | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); la model card remite a ggufvault/VoxCPM2-GGUF para Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); repositorio de 2,5 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de las etiquetas "diffusion", "audio", "text-to-speech", "voice-cloning" y "voice-design". No se detalla el número de capas, la dimensión oculta, el mecanismo de atención ni el proceso de entrenamiento del modelo original openbmb/VoxCPM2 (tokens, composición del dataset, RLHF/DPO). Este repositorio es únicamente una cuantización de terceros, por lo que no aporta información sobre el entrenamiento del modelo base.

Sí se documenta el proceso de cuantización: ggufvault aplica cuantizaciones no lineales IQ* con protección de tensores de salida y embeddings en Q8_0, perfil de protección de tensores `sota_protect` y corpus de referencia `bartowski_v6`. El corpus de calibración es "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros de pasada `--chunks 40` y `--chunk 512` (~20.480 tokens de calibración). La plantilla de chat embebida es ChatML copiada de openbmb/VoxCPM2, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Síntesis de voz (text-to-speech) según los tags de la model card.
- Clonación de voz y diseño de voz (voice cloning, voice design).
- Capacidad de difusión para generación de audio, según los tags "diffusion" y "audio".
- Multilingüe en ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finés y francés.
- Conversacional: el tag "conversational" y el formato ChatML sugieren uso en diálogo.
- Compatible con endpoints (tag "endpoints_compatible") y con la plantilla Jinja para `--jinja`.
- No se documentan capacidades de tool calling, function calling, razonamiento matemático ni visión en la model card; los tags de pipeline (text-generation) y de librería (transformers) no coinciden con la naturaleza TTS descrita.

## Casos de uso

- El requisito de esta ficha es ofrecer casos concretos, pero la model card no describe escenarios de uso. A partir de las capacidades declaradas (TTS, clonación de voz, diseño de voz, multilingüe), los usos posibles serían la generación de audio hablado a partir de texto en los ocho idiomas soportados, la personalización de voces mediante clonación, la creación de avisos y locuciones para aplicaciones, y la integración en pipelines de audio locales mediante llama.cpp u Ollama. No obstante, al no existir documentación de uso en la información proporcionada, estos escenarios deben considerarse orientativos y requieren validación con el modelo base openbmb/VoxCPM2.
- No se dispone de documentación de la model card sobre casos de uso concretos, por lo que no se pueden detallar seis escenarios con datos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de calidad de audio o TTS.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1,5 GB para IQ4_NL e IQ4_XS; ~1,4 GB para IQ3_M.
- Tamaños de archivo: IQ4_NL 0,91 GB, IQ4_XS 0,87 GB, IQ3_M 0,75 GB.
- Cabe en GPU de consumo: por el tamaño de los archivos, es apto para tarjetas con 4 GB o más de VRAM (no se especifican modelos concretos en la documentación).
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Configuración de ejemplo: `-ngl 99 -fa auto` para descarga completa en GPU y Flash Attention automática; contexto de ejemplo `-c 8192`; plantilla `--jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. Como referencia, el propio repositorio enlaza la variante de cuantizaciones estáticas ggufvault/VoxCPM2-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base, que sería la alternativa directa dentro de la misma familia:

| Variante | Cuantizaciones | Tamaño aproximado | Licencia |
|---|---|---|---|
| VoxCPM2-i1-GGUF (este repo) | IQ4_NL, IQ4_XS, IQ3_M | 0,75–0,91 GB | apache-2.0 |
| VoxCPM2-GGUF | Q8_0, Q6_K, Q5_K_M, Q4_K_M | No disponible | apache-2.0 |
| Modelo base openbmb/VoxCPM2 | Pesos completos | No disponible | apache-2.0 |

## Limitaciones y advertencias

- Inconsistencia de parámetros: los metadatos del Hub indican 1.471.744.128 parámetros y la model card afirma 2.29B; conviene verificar antes de planificar recursos.
- Discrepancia de pipeline: el Hub etiqueta el modelo como text-generation y la cultura de transformers, pero la model card lo describe como TTS con difusión y audio. El uso real como generador de texto podría no corresponder a lo esperado.
- No hay documentación de sesgos, riesgo de alucinación ni limitaciones de idioma más allá de la lista de ocho idiomas.
- La cuantización IQ de 3 y 4 bits puede degradar la calidad del audio respecto a los pesos completos; no se aportan métricas de calidad.
- La model card no especifica restricciones adicionales de uso comercial más allá de la licencia Apache 2.0; deben revisarse los términos de la licencia del modelo base openbmb/VoxCPM2.
- El uso de clonación de voz conlleva riesgos de suplantación y requiere cumplimiento normativo sobre voz y datos personales; la model card no incluye advertencias al respecto.
- El repositorio tiene 1.108 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros no oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Variante de cuantizaciones estáticas: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos directos:
  - https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_NL.gguf
  - https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ4_XS.gguf
  - https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF/resolve/main/VoxCPM2.i1-IQ3_M.gguf
