# minicx/MiniCPM5-15B-A2.5B-agent-harness-lora-GGUF

## Resumen

MiniCPM5-15B-A2.5B-agent-harness-lora-GGUF es la conversion a formato GGUF de un adaptador LoRA (rango 32, precision F16) entrenado sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) de la familia MiniCPM5 desarrollada por OpenBMB. El adaptador esta orientado a tareas de tool calling y agentes de codigo (coding-agent), y su publicacion en formato GGUF busca facilitar su uso directo con llama.cpp mediante el flag `--lora`, sin necesidad de fusionar los pesos.

El repositorio lo publica el usuario minicx y contiene unicamente el adaptador (32,93 MiB, 34.528.864 bytes), no el modelo completo. El adaptador se compone de 336 tensores (pares `lora_a`/`lora_b` para 168 pesos objetivo) que cubren las capas 0 a 27 en las proyecciones de atencion (`attn_k`, `attn_v`, `attn_output`), el MLP denso de la capa 0 y los expertos compartidos (`ffn_gate_shexp`, `ffn_up_shexp`, `ffn_down_shexp`) de las capas 1 a 27.

Su relevancia practica reside en que permite aplicar un ajuste fino orientado a agentes sobre el modelo base MiniCPM5-15B-A2.5B directamente en llama.cpp, con soporte declarado de contexto de hasta 262.144 tokens en la invocacion de ejemplo, y con licencia Apache-2.0 tanto del adaptador como del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer MoE MiniCPM5 (`general.architecture = minicpm5_moe`) |
| Parametros totales | 17.252.352 (adaptador LoRA); el modelo base es de 15B con 2,5B activos segun su denominacion |
| Parametros activos | no disponible (el modelo base se denomina A2.5B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | hasta 262.144 tokens en el ejemplo de uso (`-c 262144`); no confirmado como limite oficial del modelo base |
| Tipos de cuantizacion | adaptador en F16; el modelo base se distribuye en GGUF (ejemplo con Q5_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA, `adapter.type = lora`, `adapter.lora.alpha = 32.0`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32.0, almacenado en F16 dentro de un contenedor GGUF con arquitectura declarada `minicpm5_moe`. Los 336 tensores del adaptador se aplican sobre 168 pesos objetivo: las proyecciones de atencion (`attn_k`, `attn_v`, `attn_output`) de las capas 0 a 27, el MLP denso de la capa 0 (`ffn_gate`, `ffn_up`, `ffn_down`) y los expertos compartidos de las capas 1 a 27 (`ffn_gate_shexp`, `ffn_up_shexp`, `ffn_down_shexp`). Esta cobertura indica que el ajuste afecta a la atencion y a los expertos compartidos del MoE, no a los expertos enrutados individuales ni al router.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. El modelo base MiniCPM5-15B-A2.5B es un MoE de la familia MiniCPM5 de OpenBMB, pero los detalles de su entrenamiento no estan incluidos en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Tool calling y function calling, segun los tags `tool-calling` y `coding-agent` del repositorio.
- Uso como agente de codigo (coding-agent) en flujos de trabajo con herramientas.
- Integracion con llama.cpp mediante `--lora` y soporte de plantillas Jinja (`--jinja`).
- Compatibilidad con el modelo base MiniCPM5-15B-A2.5B y con la variante nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el adaptador esta disenado especificamente para coding-agent y tool calling, por lo que puede aplicarse sobre el modelo base en llama.cpp para tareas de generacion y edicion de codigo con invocacion de herramientas, sin depender de servicios en la nube.
- Automatizacion de pipelines de CI/CD: integrado en llama-server con `--jinja`, el modelo puede recibir plantillas de herramientas y ejecutar pasos de analisis o correccion de codigo dentro de un pipeline, con el adaptador aportando el comportamiento agentico.
- Asistentes de terminal y CLI: al ejecutarse con llama.cpp, puede desplegarse en entornos de desarrollo locales donde el modelo invoca comandos o funciones definidas por el usuario mediante tool calling.
- Atencion al cliente con contexto largo: el ejemplo de uso configura una ventana de 262.144 tokens, lo que permite gestionar conversaciones multi-turno extensas o documentacion de referencia larga dentro de una misma sesion.
- Prototipado de agentes multi-paso: el ajuste orientado a harness de agentes permite experimentar con razonamiento en varios pasos y encadenamiento de herramientas sobre un modelo MoE de 15B con solo 2,5B activos, reduciendo el coste computacional frente a modelos densos equivalentes.
- Evaluacion de adaptadores LoRA en produccion: el formato GGUF permite comparar el comportamiento del adaptador frente al modelo base sin fusionar pesos, facilitando pruebas A/B y despliegues reversibles en llama.cpp.
- Despliegue en hardware de gama consumer: al ser un adaptador de 32,93 MiB que se aplica sobre un modelo base cuantizado (por ejemplo Q5_K_M), el conjunto puede ejecutarse en GPUs consumer con suficiente VRAM para el modelo base, aunque el requisito exacto depende de la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 32,93 MiB en F16, por lo que su coste de VRAM es despreciable frente al modelo base.
- El requisito real de VRAM lo determina el modelo base MiniCPM5-15B-A2.5B en la cuantizacion elegida; no se dispone de cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un MoE con 2,5B parametros activos, es plausible que quepa en GPUs consumer de gama alta, pero no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `minicpm5_moe` (PR #32644 o superior), flag `--lora` para cargar el adaptador y `--jinja` para plantillas. Tambien puede cargarse sobre nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minicx/MiniCPM5-15B-A2.5B-agent-harness-lora-GGUF | Adaptador LoRA (17.252.352) sobre base de 15B/A2.5B | hasta 262.144 en ejemplo de uso | Apache-2.0 | GGUF (LoRA) | Ajuste para tool calling y coding-agent |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2,5B activos (segun denominacion) | no disponible | Apache-2.0 | safetensors (base) | Modelo base sin ajuste agentico |
| nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF | 15B/A2.5B | no disponible | no disponible | GGUF | Variante que preserva router y embeddings, compatible con este adaptador |
| EngineeringWithJay/MiniCPM5-15B-A2.5B-agent-harness-lora | Adaptador LoRA | no disponible | Apache-2.0 | safetensors (LoRA) | Adaptador original del que deriva esta conversion GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA, no el modelo base; es imprescindible descargar y cargar por separado un GGUF del modelo MiniCPM5-15B-A2.5B.
- Requiere una version de llama.cpp con soporte para `minicpm5_moe` (PR #32644 o superior); versiones anteriores no cargaran el adaptador.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del adaptador ni del modelo base.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- El limite de contexto de 262.144 tokens aparece solo en el ejemplo de uso y no se confirma como limite oficial del modelo base.
- El adaptador no modifica el router ni los expertos enrutados individuales, solo atencion, MLP denso de la capa 0 y expertos compartidos; su efecto sobre el enrutamiento del MoE es indirecto.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de la variante Unbound antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minicx/MiniCPM5-15B-A2.5B-agent-harness-lora-GGUF
- Adaptador LoRA original: https://huggingface.co/EngineeringWithJay/MiniCPM5-15B-A2.5B-agent-harness-lora
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante GGUF compatible: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
