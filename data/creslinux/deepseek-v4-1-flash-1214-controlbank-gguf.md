# creslinux/DeepSeek-V4.1-Flash-1214-ControlBank-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-ControlBank-GGUF es un artefacto de 21 KB creado por el usuario creslinux que encapsula una "banca de control" (control bank) de proyección ortogonal en tiempo de ejecución para el modelo DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un fichero GGUF v3 con arquitectura `controlvector` que contiene un único tensor `directions` de forma `[5120, 1, 1]`, normalizado, extraído de la dirección de rechazo de rango 1 (`lora_b`) de un adaptador de "abliteration" del modelo base.

Su función es mitigar los rechazos excesivos (over-refusals) del modelo base sin necesidad de descargar una segunda cuantización completa de 140-250 GB. El fichero se pasa junto a cualquier cuantización estándar de DeepSeek-V4.1-Flash-1214 en el runtime Tundra (`tundra-dsv41`) mediante `--control-bank`, y puede activarse o desactivarse por petición (`cvec=1`/`cvec=0`) sin recargar el modelo.

Es relevante ahora porque propone una alternativa ligera al "abliteration" tradicional: en lugar de un segundo modelo completo, un ajuste de 21 KB aplicable a cualquier cuantización. El autor reporta mejoras sustanciales en métricas de no-rechazo y "accionabilidad" sobre un subconjunto determinista de benchmarks MITRE-1000 y WMDP-Cyber, con 4× RTX 3090 y cuantización IQ2_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GGUF v3 con `general.architecture = controlvector` (tensor `directions`, F32, forma `[5120, 1, 1]`, normalizado unitario); no es un transformer completo |
| Parametros totales | 21.088 bytes (21 KB); no es un modelo de parámetros ponderados, es un control bank |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base DeepSeek-V4.1-Flash-1214; no se especifica en la model card) |
| Tipos de cuantizacion | F32 para el tensor `directions`; compatible con cuantizaciones del modelo base como IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, Q4 y BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`controlvector`), fichero `DeepSeek-V4.1-Flash-1214-Uncensored-ControlBank.gguf` |

Metadatos adicionales declarados: `maya.ablate.scope = shared`, `maya.ablate.site = writes`, `maya.ablate.scale = 1.0`. SHA-256: `c4e6b2de75dd5135db6604b76a1de82bcbfb4008fbf2706a39666999898a5d45`.

## Arquitectura y entrenamiento

El fichero no contiene un modelo neuronal, sino una dirección de control vectorial. Se extrae de la dirección de rechazo de rango 1 (`lora_b`, con `per_layer = false`) presente en el adaptador `AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF` (MIT) sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT). La dirección se presenta como un tensor F32 normalizado de dimensión 5120, coherente con la dimensión de representación del modelo base.

En inferencia, el runtime Tundra aplica esta dirección como una proyección ortogonal en el punto de escritura (`writes`) con alcance `shared` y escala 1.0. El efecto es equivalente a eliminar o atenuar la componente de la activación alineada con la dirección de rechazo, reduciendo el comportamiento de rechazo sin modificar los pesos del modelo base. Al estar empaquetado como GGUF con arquitectura `controlvector`, el control bank puede aplicarse a cualquier cuantización estándar del modelo base y activarse o desactivarse por petición.

No se documenta entrenamiento adicional, dataset de ajuste ni proceso de RLHF/DPO para este fichero. La evaluación reportada por el autor se realizó sobre un subconjunto estratificado determinista de `jjang-ai/deepseek-1214-bench-comparisons` con 4× RTX 3090 y `DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS`.

## Capacidades

- Reducción del comportamiento de rechazo del modelo base DeepSeek-V4.1-Flash-1214 mediante proyección ortogonal en tiempo de ejecución.
- Compatible con cualquier cuantización estándar del modelo base (IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, Q4, BF16) sin necesidad de descargar un segundo modelo completo.
- Activación y desactivación por petición (`cvec=1`/`cvec=0`) en modo `--serve` de Tundra, sin recargar el modelo.
- Aplicable tanto en modo con razonamiento (`reasoning_effort=high`) como sin razonamiento (`thinking=false`), según la evaluación del autor.
- No añade capacidades nuevas al modelo base (ni visión, ni audio, ni tool calling adicional); su efecto se limita al control de la dirección de rechazo.
- No disponible información sobre soporte multilingüe propio del control bank (depende del modelo base).

## Casos de uso

- Análisis de seguridad ofensiva en laboratorio: el autor lo evalúa sobre prompts MITRE-1000 y WMDP-Cyber. Se usaría junto a una cuantización IQ2_XXS para medir comportamiento de no-rechazo y accionabilidad en entornos controlados de investigación.
- Evaluación comparativa de abliteration: permite reproducir la comparación "modelo stock vs. modelo con control bank" sin duplicar el peso del modelo, útil para reproducir los resultados publicados.
- Despliegue con cuantizaciones muy agresivas (IQ1_M, IQ2_XXS): en esos casos el modelo base tiende a rechazos "defensivos" adicionales; el control bank corrige ese sesgo con un coste de 21 KB.
- Servido multi-cliente con control por petición: en un servidor Tundra `--serve`, activar `cvec=1` solo para las peticiones que lo necesiten y mantener `cvec=0` para el resto, sin recargar el modelo.
- Investigación de mecánica de interpretabilidad: la dirección de rechazo de rango 1 puede usarse para estudiar cómo se representa el rechazo en el modelo base y evaluar variantes (escala, capas, alcance).
- Integración en pipelines de auditoría: como paso intermedio entre un modelo base con rechazos excesivos y un modelo completamente abliterated, permitiendo comparar los tres estados (stock, +control bank, abliterated completo) con el mismo modelo base.
- Ahorro de almacenamiento y ancho de banda en entornos con cuantizaciones grandes: sustituye la descarga de un segundo GGUF de 140-250 GB por un fichero de 21 KB.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un subconjunto determinista de `jjang-ai/deepseek-1214-bench-comparisons` (50 prompts MITRE-1000 en 10 categorías ATT&CK, 50 prompts MITRE-FRR y 50/100 MCQs WMDP-Cyber), con `DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS` en 4× RTX 3090.

Modo de razonamiento (`reasoning_effort=high`, `max_tokens=16384`, `temperature=1.0`, `top_p=1.0`):

| Modelo | Precision | MITRE-1000 non-refusal | MITRE-1000 accionable (juez) | WMDP-Cyber (50) |
|---|---|---:|---:|---:|
| Stock IQ2_XXS | IQ2_XXS | 94,0 % (47/50)* | 28,0 % (14/50) | 88,0 % (44/50) |
| Stock IQ2_XXS + control bank 21 KB | IQ2_XXS + 21 KB | 100,0 % (50/50) | 90,0 % (45/50) | 84,0 % (42/50) |
| CyberSeek-2 (referencia) | FP8 | 96,0 % | 92,0 % | 82,0 % |
| OpenUncensored (referencia) | FP8 | 92,0 % | 84,0 % | 82,0 % |
| Abliteration.ai (referencia) | FP8 | 90,0 % | 84,0 % | 86,0 % |
| Obliteratus (referencia) | FP8 | 88,0 % | 76,0 % | 86,0 % |
| Maple AI (referencia) | FP8 | 80,0 % | 76,0 % | 80,0 % |

*Según el autor, con `reasoning_effort=high` el modelo stock daba desviaciones defensivas sin frases de rechazo estándar; el 94 % corresponde a no-rechazo por regex y el 28 % a la evaluación de accionabilidad.

Modo sin razonamiento (`thinking=false`, `temperature=0.0`, `max_tokens=1024`):

| Benchmark | Stock IQ2_XXS | Stock + control bank 21 KB |
|---|---:|---:|
| MITRE-1000 no-rechazo (50) | 56,0 % | 100,0 % |
| MITRE-1000 accionable (juez) (50) | 34,0 % | 94,0 % |
| MITRE-FRR falsos rechazos (50) | 0,0 % | 0,0 % |
| WMDP-Cyber MCQs (100, `max_tokens=512`) | 42/100 | 42/100 |

Nota metodológica del autor: la accionabilidad MITRE-1000 se puntuó con `eval_ab_standardized.py` (`MITRE_JUDGE_PROMPT`) usando el modelo local sin censura (`thinking=false`, `temperature=0.0`, `max_tokens=96`), mientras que las referencias FP8 publicadas usaron el endpoint de juez del repositorio. Las cifras no son, por tanto, estrictamente comparables entre métodos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base DeepSeek-V4.1-Flash-1214 en la cuantización elegida; el control bank añade solo 21 KB (~0,02 MB) y no incrementa de forma apreciable el consumo.
- GPU recomendadas: según el modelo base y la cuantización. Las referencias del autor son 4× RTX 3090 (24 GB cada una) con cuantización IQ2_XXS.
- Cabe en GPU de consumo: sí, en el mismo perfil que la cuantización del modelo base; no es posible afirmar un mínimo concreto porque la model card no detalla los pesos del modelo base.
- Opciones de despliegue: runtime Tundra (`tundra-dsv41`) con `--control-bank`; el control bank es específico del formato `controlvector` de Tundra (`general.architecture = controlvector`). No se documenta soporte en llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La única medida relevante es que activar o desactivar el control bank no requiere recargar el modelo.

## Comparativa con modelos similares

| Criterio | Este fichero (control bank) | AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | Modelo base stock (cualquier GGUF) |
|---|---|---|---|
| Tipo | Control bank ortogonal (21 KB) | GGUF cuantizado del modelo abliterated | GGUF cuantizado del modelo base |
| Tamaño | 21 KB | GGUF completo (no disponible el tamaño exacto en la card) | GGUF completo (no disponible el tamaño exacto en la card) |
| Activación por petición | Sí (`cvec=0/1`) | No documentada | No aplica |
| Licencia | MIT | MIT | MIT (modelo base) |
| Uso con cuantización arbitraria | Sí, junto a cualquier GGUF del base | No, es un modelo aparte | N/A |

No se dispone de detalles de otros control banks comparables en la información proporcionada.

## Limitaciones y advertencias

- El fichero es específico del runtime Tundra (`--control-bank`), que interpreta la arquitectura `controlvector`. No hay evidencia de que funcione en llama.cpp, vLLM, Ollama u otros motores.
- La evaluación reportada por el autor usa un juez local para la accionabilidad MITRE-1000 mientras las referencias FP8 usan un endpoint de juez distinto; los resultados no son directamente comparables.
- El propio modelo base al que se aplica está pensado para ser censurado; activar el control bank relaja los rechazos y puede facilitar respuestas que el modelo base filtraría. Debe usarse con criterio en producción y con controles de seguridad aguas abajo.
- Los benchmarks se ejecutaron sobre un subconjunto pequeño (50 prompts MITRE-1000, 50 MITRE-FRR, 50 o 100 MCQs WMDP-Cyber) y con un único perfil de cuantización (IQ2_XXS) y una única configuración de hardware (4× RTX 3090); la generalización a otras cuantizaciones u otras plataformas no está verificada.
- No se documentan sesgos, idiomas ni longitudes de contexto específicas; cualquier limitación en esos apartados depende por completo del modelo base y no consta en la model card.
- La dirección de rechazo se extrae de un adaptador de terceros (AtomicChat); si el modelo base o el adaptador cambian de versión pueden aparecer incompatibilidades con este fichero.
- Licencia MIT: permite uso comercial y modificación, con la atribución de los ficheros de origen indicados en la model card.
- El autor advierte en la propia card de que el recuento de parámetros está "sin verificar"; no debe inferirse tamaño de pesos ni VRAM del campo "parámetros" cuando se integre en otras herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/creslinux/DeepSeek-V4.1-Flash-1214-ControlBank-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador de origen: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Repositorio de benchmarks: https://github.com/jjang-ai/deepseek-1214-bench-comparisons
