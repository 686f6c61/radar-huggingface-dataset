# Mateenkhan1122/alif-urdu-06-100m

## Resumen

MSSE-100M-Arabic-6 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen. Se trata de un modelo base preentrenado de tipo causal con arquitectura Mixture-of-Experts (MoE) dispersa de aproximadamente 98,55 millones de parametros totales, de los que unos 61 millones se activan por token.

El modelo combina atencion multi-escala (capas locales con ventana deslizante de 4096 tokens y capas globales en las posiciones 3, 7 y 11) con expertos enrutados por token: cada capa tiene un experto compartido siempre activo y seis expertos enrutados de los que se seleccionan los dos mejores. Se entreno con 625 millones de tokens objetivo y una longitud de secuencia de 2048 tokens, con un vocabulario de 48.000 tokens.

Es relevante como pieza de investigacion sobre MoE de escala reducida en arabe: permite estudiar enrutamiento, balanceo de carga y eficiencia computacional en modelos pequenos que caben en GPU de consumo. Al ser un modelo base sin ajuste por instrucciones ni alineamiento de seguridad, su uso principal es experimental, educativo y como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE dispersa con atencion multi-escala (GQA) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |
| Vocabulario | 48.000 tokens |
| Capas | 12, hidden size 512 |
| Cabezas de atencion | 8 cabezas de consulta, 2 cabezas clave-valor (GQA) |
| Expertos por capa | 1 compartido + 6 enrutados (top-2 por token) |
| Tokenizer | MSSE-Tokenizer |

Desglose de parametros por componente:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (atado) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas y dimension oculta 512. La atencion usa grouped-query attention con 8 cabezas de consulta y 2 de clave-valor, con atencion local de ventana deslizante de 4096 tokens en la mayoria de capas y atencion global en las capas 3, 7 y 11 (indexadas desde 0). Dado que las secuencias de entrenamiento fueron de 2048 tokens, la ventana de 4096 no se exploto plenamente durante el preentrenamiento. Cada capa incorpora un bloque MoE con un experto compartido siempre activo y seis expertos enrutados con SwiGLU de tamano intermedio 512, seleccionando top-2 por token; el router emplea una perdida auxiliar de balanceo de carga con coeficiente 0,01. Se usan RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo.

El entrenamiento empleo AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del maximo, weight decay de 0,1 y recorte de gradiente de 1,0. Se procesaron 131.072 tokens por paso del optimizador durante aproximadamente 4.769 pasos en precision mixta (bfloat16 o float16), con semilla de inicializacion 1234 compartida por toda la familia. Los datos provienen del dataset MSSE-Dataset-Arabic: el texto se extrae de cada registro uniendo campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento anadiendole el token de fin de secuencia y se empaqueta en secuencias de longitud fija. No hubo etapa de ajuste por instrucciones ni de alineamiento de seguridad.

## Capacidades

- Generacion de texto autoregresiva en arabe sobre un modelo base preentrenado.
- Modelado de lenguaje causal con prediccion del siguiente token.
- Enrutamiento MoE con expertos compartidos y top-2, disenado para eficiencia con menor computo por token que el total de parametros sugiere.
- Atencion multi-escala con ventana deslizante y capas globales intercaladas.
- No dispone de ajuste por instrucciones ni de alineamiento de seguridad, por lo que no sigue instrucciones de forma fiable.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de vision, audio, razonamiento explicito o modo de pensamiento.
- Capacidad multilingue limitada al arabe; el autor advierte de resultados debiles fuera de ese idioma.

## Casos de uso

- Investigacion sobre MoE de escala reducida: el modelo permite estudiar el comportamiento de routers, el balanceo de carga y la contribucion de los expertos compartidos en un modelo de 98,55 millones de parametros facil de inspeccionar y reproducir.
- Educacion y experimentacion: su tamano reducido y su codigo propio (model.py) lo hacen adecuado para cursos de arquitecturas transformadoras y MoE donde se quiera ejecutar en local.
- Punto de partida para fine-tuning en arabe: al ser un modelo base preentrenado con licencia CC-BY-4.0, puede adaptarse a tareas especificas de dominio mediante entrenamiento supervisado adicional.
- Generacion de texto exploratoria en arabe: prototipado de continuaciones textuales para evaluar la calidad del tokenizador MSSE-Tokenizer y del preentrenamiento.
- Comparativas de familias de modelos: permite contrastar el rendimiento de la familia MSSE-100M (variantes en arabe y urdu) para analizar diferencias entre categorias linguisticas del mismo presupuesto de entrenamiento.
- Investigacion sobre atencion multi-escala: las capas locales con ventana de 4096 y las globales en posiciones 3, 7 y 11 ofrecen un caso de estudio para medir el impacto de disenos de contexto hibridos en modelos pequenos.
- Experimentos de cuantizacion y despliegue: el modelo puede servir como banco de pruebas para medir latencia y memoria en GPU de consumo con distintas precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una perdida aproximada de 2 a 3 durante el entrenamiento, sin datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas. La model card indica que la perdida por si sola no refleja la utilidad o precision de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,2 GB para pesos (98,55 millones de parametros), mas memoria para activaciones y contexto.
- En cuantizacion a 8 bits o 4 bits, la huella de pesos se reduce teoricamente a ~0,1 GB y ~0,05 GB respectivamente, aunque no se publican checkpoints cuantizados.
- Cabe con holgura en cualquier GPU de consumo (por ejemplo RTX 3060, RTX 4090) e incluso en CPU, dado su tamano de 98,55 millones de parametros.
- No requiere GPU de centro de datos (A100, H100) para inferencia.
- Opciones de despliegue: el modelo usa codigo propio (model.py) y no es compatible con AutoModelForCausalLM; el ejemplo oficial usa torch, safetensors, tokenizers y huggingface_hub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- El repositorio del modelo ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Idioma | Licencia | Compatibilidad con ecosistema |
|---|---|---|---|---|---|
| MSSE-100M-Arabic-6 | ~61 M (98,55 M totales) | 2048 entrenados (8192 configurado) | Arabe | CC-BY-4.0 | Codigo propio (no AutoModelForCausalLM) |
| MSSE-100M-Urdu-1 a Urdu-8 | No disponible | No disponible | Urdu | No disponible | Codigo propio de la misma familia |
| Otras alternativas publicas de ~100 M en arabe | No disponible | No disponible | Arabe | No disponible | No disponible |

Los modelos comparables mas directos son las variantes MSSE-100M-Urdu de la misma familia, con 625 millones de tokens objetivo y la misma semilla de inicializacion (1234). No se dispone en la informacion proporcionada de benchmarks ni de especificaciones detalladas de esos modelos, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo base pequeno (98,55 millones de parametros totales, ~61 millones activos): puede producir texto falso, repetitivo o incoherente.
- No ha pasado por ajuste por instrucciones ni alineamiento de seguridad; es probable que no siga instrucciones.
- Riesgo de alucinacion elevado, consistente con su escala y volumen de entrenamiento (625 millones de tokens).
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado exclusivamente en arabe; se esperan resultados debiles en otros idiomas, incluido el castellano.
- La ventana declarada de 8192 tokens no se entreno mas alla de 2048, por lo que el comportamiento en contextos largos es incierto.
- El uso esta fuera de alcance en decisiones medicas, legales, financieras o de seguridad y en cualquier aplicacion donde un error pueda causar dano.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor emite recomendaciones de uso responsable que no anaden condiciones a la licencia.
- La model card incluye avisos eticos (no usar el modelo para ataques, malware, fraude, acoso, invasion de privacidad o desinformacion) y recomienda revision humana de las salidas.
- El nombre del repositorio menciona "urdu" pero el contenido y los metadatos indican arabe; conviene verificar los artefactos antes de integrarlos.
- No es cargable mediante AutoModelForCausalLM; requiere el codigo model.py del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-06-100m
- Tokenizer MSSE: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Arabic (referencia en la model card): https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Variante MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Variante MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Variante MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Variante MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Variante MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Variante MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Variante MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Variante MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8 (enlace truncado en la model card)
