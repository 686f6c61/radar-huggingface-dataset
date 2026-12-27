# 4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF es un paquete GGUF derivado del modelo Muse-Glimmer-1.5-30B (atribuido a Meta en la model card, sin ser una versión oficial) en su variante ablacionada CHiPS-V2 de la comunidad. Lo publica el usuario 4ltena (Altena Works) como retrofit "Method C GGUF-Direct": los 731 tensores cuantizados en UD-Q5_K_M se copian sin recuantizar y se les añade metainformación KV `noesis_halo.*` junto a un codificador de resúmenes temáticos (`NeuralTopicGistEncoder`) de 2.146.305 parámetros entrenado sobre estados ocultos extraídos directamente del GGUF.

El problema que aborda es la gestión de contexto largo en modelos cuantizados: la extensión Noesis-Halo v2 enruta y resume temáticamente el prefijo para recuperar identificadores expulsados cuando la secuencia supera la ventana (la model card verifica la recuperación exacta por encima de 1.024 tokens). Es relevante ahora porque permite aplicar esa técnica sin degradar los pesos cuantizados originales, manteniendo las huellas SHA-256 del upstream.

El modelo es de generación de texto conversacional, está etiquetado como multilingüe (inglés y japonés declarados explícitamente) y se distribuye bajo una licencia compuesta: MITNC-1.0 para el empaquetado y el codificador de Altena Works, y Apache-2.0 más una política de uso para los pesos upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer; modelo base de 52 capas según los manifiestos de la model card) |
| Parámetros totales | Nombre del modelo: 30B (recuento no verificado); el codificador noesis_halo añade 2.146.305 parámetros |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Etiquetado long-context; se verifica manejo de desbordes superiores a 1.024 tokens mediante Noesis-Halo v2. Longitud nativa no disponible |
| Tipos de cuantización | UD-Q5_K_M (la documentación del upstream menciona además una variante INT4 separada) |
| Idiomas soportados | Inglés (en), japonés (ja), multilingüe |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0) para el empaquetado, codificador y derivados de Altena Works; pesos upstream bajo Apache-2.0 y USAGE_POLICY.md |
| Formato de pesos | GGUF (17,88 GiB, 731 tensores) más noesis_halo.safetensors (8,21 MiB, 5 tensores) y ficheros JSON de configuración y verificación |

## Arquitectura y entrenamiento

Es un transformer denso de la familia Muse-Glimmer de 30B, cuya variante CHiPS-V2 ablacionada edita 13 tensores de peso en las capas 18 a 31 (según la model card). Sobre esa base GGUF ya cuantizada en UD-Q5_K_M (16 KVs de metainformación añadidos), el autor aplica el método Noesis-Halo v2: una extensión de inferencia que mantiene un resumen temático del contexto mediante un codificador dedicado (`NeuralTopicGistEncoder`, hidden=6656 → d_gist=256, d_mid=64, tap_layer=36) que toma los estados ocultos al 70% de profundidad (capa 36 de 52).

El entrenamiento del codificador se realizó exclusivamente sobre estados ocultos extraídos del GGUF cuantizado con `llama-noesis-tap-dump`, usando WikiText-2 train y OpenFrontier-10K sin datos de QA ni de diálogo (672 pares). Los resultados reportados muestran mejoras respecto a reutilizar el codificador del modelo INT4 base: 52,68% frente a 50,89% en Top-5 de WikiText-2 (+1,79 pt), 9,82% frente a 5,36% en Top-1 de OpenFrontier-10K (+4,46 pt) y 31,25% frente a 25,89% en Top-5 (+5,36 pt). No se documentan en la información proporcionada detalles del entrenamiento original de Muse-Glimmer-1.5-30B (tokens, composición del dataset ni métodos de alineación como RLHF o DPO).

## Capacidades

- Generación de texto conversacional multilingüe (inglés y japonés declarados).
- Gestión de contexto largo con Noesis-Halo v2: enrutamiento temático y resumen para recuperar información expulsada de la ventana.
- Compatibilidad con `llama-cpp` y con el servidor `llama-server` de la bifurcación `llama.cpp-noesis`, incluyendo endpoints compatibles.
- Etiquetado "abliterated", lo que indica que la variante CHiPS-Abliterated-V2 ha eliminado o reducido los mecanismos de rechazo del modelo base.
- Soporte de cuantizaciones preparadas para inferencia en CPU/GPU híbrida vía offload de capas.
- No se documenta soporte de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- **Conversaciones con contexto largo en local**: el modelo puede mantener diálogos extensos y recuperar identificadores del prefijo tras desbordar la ventana gracias a Noesis-Halo v2, verificado por encima de 1.024 tokens, con inferencia en un equipo con GPU de 16 GB y offload a CPU.
- **Asistentes en japonés e inglés**: al declarar ambos idiomas y un perfil multilingüe, sirve para atención al usuario o documentación técnica bilingüe en producción sin modelos separados por idioma.
- **Generación de texto sin filtros en entornos controlados**: la naturaleza abliterada del modelo reduce los rechazos artificiales, útil para estudios de seguridad, red teaming o generación creativa sin moderación rígida dentro de un uso investigador.
- **Investigación sobre gestión de contexto**: el paquete permite reproducir y comparar el efecto de Noesis-Halo v2 frente al modelo base sin recuantizar pesos, con ficheros de verificación SHA-256 y manifiestos machine-readable incluidos.
- **Despliegue con llama-server compatible con OpenAI**: los tags `endpoints_compatible` y `conversational` permiten integrarlo detrás de APIs existentes en una arquitectura híbrida GPU/CPU con `-ngl` para repartir capas.
- **Procesamiento de documentos técnicos extensos**: la combinación de Q5_K_M (17,88 GiB) y un resumen temático de 256 dimensiones permite clasificar y resumir documentos largos sin memoria explícita del prefijo completo.
- **Prototipos de recuperación semántica de turnos**: el codificador de 2,1M de parámetros que produce el gist a partir de la capa 36 puede reutilizarse para indexar o enrutar fragmentos temáticos en el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de validación de la calidad del codificador de resúmenes temáticos:

| Codificador de gist | WikiText-2 Top-5 | OpenFrontier-10K Top-1 | OpenFrontier-10K Top-5 |
|---|---|---|---|
| Gist del modelo INT4 base (reutilizado) | 50,89% | 5,36% | 25,89% |
| Gist dedicado CHiPS-V2 Method C (incluido) | 52,68% (+1,79 pt) | 9,82% (+4,46 pt) | 31,25% (+5,36 pt) |

## Requisitos de hardware

- **VRAM estimada**: 17,88 GiB de pesos GGUF en Q5_K_M; en la verificación E2E con `-ngl 38` se usaron 12,88 GiB de VRAM (incluidos 74 MiB de KV) más 5,81 GiB de RAM cuando parte de las capas quedan en CPU.
- **GPU recomendadas**: la prueba de referencia se ejecuta con una RTX 5070 Ti de 16 GB y offload a CPU. GPUs de 24 GB o superiores (RTX 4090, A100, H100) permiten cargar más capas o toda la cuantización.
- **¿Cabe en GPU de consumo?**: sí, en GPUs de 16 GB y superiores con offload de capas (`-ngl`); el requisito de RAM adicional será de alrededor de 6 GiB en configuraciones parciales.
- **Opciones de despliegue**: `llama-server` de Altena-Works/llama.cpp-noesis (necesario para leer la metainformación noesis_halo.* v2); el GGUF también es compatible con llama.cpp estándar aunque sin el enrutamiento de halo.
- **Latencia y throughput**: 32,0 tok/s de prompt y 6,4 tok/s de generación en la configuración verificada (-ngl 38, RTX 5070 Ti + CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF | 30B (nombre) + 2,1M gist | Long-context con Halo v2, verificado >1.024 tokens | Métricas del gist: 52,68% WT2 Top-5; benchmarks generales no disponibles | MITNC-1.0 + Apache-2.0 upstream | HF (0 descargas, 0 likes) |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | 30B (nombre) | No disponible | No disponible | No disponible | HF (origen del GGUF) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B (nombre) | No disponible | No disponible | No disponible | HF (quantizaciones estándar) |
| meta-models/Muse-Glimmer-1.5-30B | 30B (nombre) | No disponible | No disponible | No disponible | HF (modelo base) |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF | 30B (nombre) | No disponible | Gist 50,89% WT2 Top-5 con el gist base | No disponible | HF (variante INT4 del mismo autor) |

No hay datos suficientes para comparar rendimiento general, latencia ni calidad conversacional frente a otros modelos de 30B de la misma categoría.

## Limitaciones y advertencias

- **No es una versión oficial**: la model card excluye explícitamente cualquier relación oficial con Meta, Unsloth o Kujirachan; es un derivado comunitario.
- **Modelo abliterado**: la eliminación de mecanismos de rechazo implica mayor riesgo de generar contenido sensible que el modelo base; requiere evaluaciones de seguridad antes del uso en producción.
- **Riesgo de alucinación**: no se reportan evaluaciones de fidelidad factual; los modelos abliterados no están alineados para corregir contenidos no deseados.
- **Contexto**: aunque se etiqueta long-context y se verifica recuperación tras el desborde, la longitud nativa máxima no está documentada.
- **Idiomas**: solo inglés y japonés están declarados explícitamente; el tag "multilingual" no detalla el resto de coberturas, por lo que el comportamiento en castellano u otros idiomas no está garantizado.
- **Licencia compuesta**: el empaquetado y el gist bajo MITNC-1.0 pueden tener restricciones propias (no detalladas en la información disponible), mientras que los pesos siguen Apache-2.0 y una política de uso (USAGE_POLICY.md); revisa ambos textos antes de un uso comercial.
- **Dependencia del runtime**: las funciones Noesis-Halo v2 solo operan con `Altena-Works/llama.cpp-noesis`, un fork concreto; con llama.cpp estándar el modelo funciona como GGUF normal sin las ventajas de enrutamiento de halo.
- **Popularidad y mantenimiento**: el repositorio tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de soporte continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF
- Modelo base (CHiPS-Abliterated-V2 GGUF): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- GGUF upstream de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4 de Noesis-Halo v2: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Implementación oficial de Noesis-Halo v2: https://github.com/Altena-Works/Noesis-Halo
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/LICENSE
- Licencia Apache-2.0 upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/LICENSE-APACHE-2.0
- Política de uso upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/USAGE_POLICY.md
