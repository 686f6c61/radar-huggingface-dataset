# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen

WizardLM-7B-Uncensored-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicado por el usuario ggufvault. Se trata de una version cuantizada en formato GGUF pensada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con tres variantes de cuantizacion no lineal del perfil i1 (iMatrix): IQ4_NL, IQ4_XS e IQ3_M.

El modelo base es un LlamaForCausalLM de 7B parametros (6.738.423.808 parametros segun los metadatos del Hub) afinado sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, lo que le da su caracter "uncensored": el ajuste evita las capas de rechazo tipicas de los modelos alineados comercialmente. La ventana de contexto maxima es de 2.048 tokens.

Su relevancia practica radica en que permite ejecutar un modelo de 7B en GPU de consumo con requisitos de memoria de entre 3,9 GB y 4,9 GB segun la cuantizacion, manteniendo una calidad razonable gracias a la calibracion por importancia (iMatrix). Es un repositorio de cuantizacion, no un modelo nuevo: no aporta mejoras de capacidad respecto al modelo base, solo compresion y compatibilidad de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); calibracion iMatrix (i1) con proteccion Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible (la model card no declara idiomas; el ajuste se hizo sobre datos en ingles) |
| Licencia | other |
| Formato de pesos | GGUF (tambien disponibles cuantizaciones K-quant estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/WizardLM-7B-Uncensored-GGUF) |

Tamano del repositorio completo: 10,9 GB. Tamano por archivo: 3,95 GB (IQ4_NL), 3,75 GB (IQ4_XS), 3,23 GB (IQ3_M).

## Arquitectura y entrenamiento

La arquitectura es la de un transformer decoder-only clasico de la familia Llama, con 7B parametros y sin mecanismos de atencion lineal, MoE ni estado recurrente. El repositorio no modifica la arquitectura: aplica cuantizacion no lineal (familia IQ) mediante llama.cpp sobre el modelo base QuixiAI/WizardLM-7B-Uncensored.

El ajuste del modelo base se realizo sobre el dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, una version sin filtrado de rechazos del dataset WizardLM/Alpaca evol-instruct. La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el caracter "uncensored" proviene del ajuste sin filtrado de seguridad, no de una tecnica de alineacion documentada.

La cuantizacion i1 se calibro con el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con los parametros --chunks 40 y --chunk 512 (~20.480 tokens de calibracion). Este perfil de calibracion importa porque busca preservar la precision en tareas conversacionales, de codigo y de razonamiento matematico, no solo en perplejidad generica.

## Capacidades

- Generacion de texto en un solo turno y conversaciones multi-turno dentro de un contexto de 2.048 tokens.
- Seguimiento de instrucciones y respuesta a prompts de estilo instructivo, heredados del ajuste WizardLM/Alpaca.
- Generacion de codigo basica y explicaciones tecnicas, favorecida por la calibracion sobre datos de codigo.
- Razonamiento matematico sencillo, reforzado por la inclusion de GSM8K en el corpus de calibracion.
- Marcado con "uncensored": el autor indica que el modelo no aplica las capas de rechazo habituales; no se documenta ningun mecanismo de filtrado activo.
- Compatibilidad con runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Soporte de tool calling: no disponible (la model card menciona tool calling solo como componente del corpus de calibracion, no como capacidad declarada del modelo).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Generacion de texto local privada: el modelo cabe en una GPU de consumo con 4 a 5 GB de memoria en IQ4_XS, lo que permite ejecutar generacion de texto sin enviar datos a servicios externos, usando llama.cpp u Ollama.
- Experimentacion con ajuste de instrucciones sin filtrado: util para investigar como se comportan los modelos afinados sobre datasets no filtrados respecto a los alineados, con la salvedad de licencia y seguridad.
- Prototipado de chatbots de dominio cerrado: con 2.048 tokens de contexto sirve para conversaciones cortas y bien acotadas, con historial recortado y un prompt de sistema que fije el estilo.
- Asistencia de redaccion y parafraseo: el ajuste instructivo permite generar variantes de texto, resumenes breves y reescrituras, con la ventaja de ejecucion local sin coste por token.
- Generacion de snippets de codigo y explicaciones: la calibracion incluye datos de Python, por lo que es razonable para ejemplos cortos y explicaciones de fragmentos, no para tareas de repositorio completo.
- Base para cuantizacion y comparativa de perfiles IQ: el repositorio ofrece tres niveles (IQ4_NL, IQ4_XS, IQ3_M) sobre el mismo modelo base, lo que permite medir el compromiso entre memoria y calidad en un entorno de pruebas controlado.
- Despliegue en hardware modesto o en CPU: con IQ3_M (3,23 GB) y un minimo de ~3,9 GB de RAM, es viable en equipos portatiles sin GPU dedicada mediante llama.cpp con offload parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni perplejidad para las cuantizaciones i1; solo declara que IQ4_NL supera a Q4_K_S en tamano similar y que IQ3_M supera a Q3_K_M, sin cifras que respalden la afirmacion.

## Requisitos de hardware

- Memoria minima estimada (incluida en la model card): ~4,9 GB para IQ4_NL (3,95 GB de archivo), ~4,5 GB para IQ4_XS (3,75 GB) y ~3,9 GB para IQ3_M (3,23 GB). Son minimos de RAM/VRAM; el margen adicional reduce el riesgo de offload involuntario.
- GPU de consumo: cabe en tarjetas con 6 GB o mas de VRAM (RTX 3060 6 GB, RTX 2060 6 GB, RTX 3050 8 GB, RTX 4060 8 GB, RTX 3070, RTX 4060 Ti 16 GB) con offload completo. En tarjetas de 4 GB conviene IQ3_M y Flash Attention activada.
- GPU de datacenter: A100, H100 y L4 ejecutan el modelo con holgura, pero el modelo esta muy por debajo de su capacidad; no se reportan datos de throughput para estos aceleradores.
- Ejecucion en CPU: viable con llama.cpp en IQ3_M o IQ4_XS; no se han publicado cifras de tokens por segundo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama (ollama run hf.co/ggufvault/...), LM Studio, Jan, KoboldCpp y Open WebUI mediante el servidor OpenAI-compatible de llama.cpp.
- Parametros recomendados por el autor: -ngl 99 y -fa auto para offload completo con Flash Attention, y -c 2048 para fijar el contexto maximo.
- Latencia y throughput: no disponibles; la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/WizardLM-7B-Uncensored-i1-GGUF | ~7B (6.738.423.808) | 2.048 tokens | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | other | Hugging Face, 1.472 descargas |
| ggufvault/WizardLM-7B-Uncensored-GGUF | ~7B | no disponible en la informacion | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Hugging Face (mencionado en la model card) |
| QuixiAI/WizardLM-7B-Uncensored | ~7B | no disponible en la informacion | pesos completos (PyTorch/safetensors) | other | Hugging Face, modelo base |
| Alternativas de 7B cuantizadas (p. ej. familia Mistral o Llama 2 con cuantizaciones IQ) | ~7B | 4.000 a 8.000 tokens en modelos comparables | GGUF | variable | no verificable con la informacion disponible |

No se dispone de datos de rendimiento de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato, contexto, licencia y disponibilidad. La diferencia principal frente al modelo base es el formato (GGUF frente a pesos completos) y el menor tamano en disco; la diferencia frente a las cuantizaciones K-quant del mismo autor es el metodo de calibracion (iMatrix frente a calibracion estandar).

## Limitaciones y advertencias

- Sesgos: el ajuste se realizo sobre un dataset "unfiltered", por lo que el modelo puede reproducir contenido toxico, sesgado o inapropiado sin aplicar rechazos. No se documenta ninguna evaluacion de sesgo.
- Alucinacion: modelo de 7B con contexto de 2.048 tokens; la probabilidad de inventar hechos, citas o codigo incorrecto es alta, especialmente fuera de tareas acotadas.
- Contexto limitado: 2.048 tokens es insuficiente para documentos largos, RAG extenso o conversaciones multi-turno largas sin recorte agresivo de historial.
- Idiomas: no se declaran idiomas soportados; el ajuste se hizo sobre datos en ingles, por lo que la calidad en castellano no esta garantizada ni medida.
- Licencia: "other", sin texto de licencia detallado en la informacion proporcionada. Antes de cualquier uso comercial hay que revisar los terminos del modelo base y del dataset de ajuste; no puede asumirse permiso de uso comercial.
- Cuantizacion: las variantes IQ de 3 y 4 bits introducen degradacion de calidad respecto a los pesos completos, no cuantificada en la model card. IQ3_M es la opcion con mayor riesgo de perdida.
- Uso en produccion: no hay evaluaciones de seguridad, ni filtros, ni datos de latencia; el modelo no es adecuado para sistemas expuestos a usuarios sin moderacion propia.
- Tool calling y agentes: no hay soporte declarado; la mencion en la model card corresponde al corpus de calibracion, no a una capacidad verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Repositorio de cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ3_M.gguf
