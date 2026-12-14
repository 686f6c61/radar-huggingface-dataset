# lylybig8/Marco-Mini-hau-500k-top8-lora-r64

## Resumen

Marco-Mini-hau-500k-top8-lora-r64 es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face. Se trata de un adaptador LoRA de rango 64 (r64) aplicado sobre el modelo base lylybig8/Marco-Mini-Base, que según las etiquetas del repositorio es un modelo de arquitectura mixture-of-experts (MoE) con capacidad multilingüe. El nombre del checkpoint sugiere un entrenamiento de 500 000 pasos o tokens (la notación "500k" no se especifica con precisión en la información disponible) con enrutamiento top-8 expertos.

El repositorio no es una model card convencional: el autor lo describe explícitamente como un archivo de ficheros auditados del directorio fuente del modelo, incluyendo pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador. Advertencia importante del propio autor: los directorios de checkpoint sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables. Los metadatos originales se preservan byte a byte bajo `original_metadata/`.

Por su naturaleza (checkpoint de entrenamiento con adaptador LoRA sobre un base MoE), no es un modelo listo para producción ni para inferencia directa sin cargar explícitamente el repositorio base. Su interés es fundamentalmente de investigación y trazabilidad del proceso de entrenamiento. El tamaño del repositorio es de 4,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, según tags del repo; detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (enrutamiento top-8 según el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (tag "multilingual"); lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA r64 + estados de entrenamiento) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un adaptador LoRA de rango 64 sobre el modelo base lylybig8/Marco-Mini-Base, que las etiquetas identifican como mixture-of-experts y multilingüe. El nombre del checkpoint ("top8") apunta a un enrutamiento con 8 expertos activos por token, pero no se especifica el número total de expertos, la dimensión oculta, el número de capas ni la ventana de contexto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO o SFT adicionales.

El repositorio preserva estados de optimizador y trainer, lo que permite inspeccionar la dinámica de entrenamiento, pero el autor advierte que los checkpoints intermedios sin pesos no son necesariamente reanudables. Los adaptadores pueden retener rutas de servidor originales en sus configuraciones, por lo que es necesario cargar explícitamente el repositorio base público correspondiente.

## Capacidades

- Generación de texto y modelado de lenguaje: capacidad esperada por herencia del modelo base, aunque no verificada en la información disponible.
- Capacidad multilingüe: el tag "multilingual" está presente, pero no se detalla la cobertura de idiomas.
- Enrutamiento MoE con top-8 expertos: según el nombre del checkpoint, aunque no se confirma en la documentación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- Al ser un checkpoint de entrenamiento con LoRA, no está pensado para uso directo en inferencia sin fusionar o cargar el adaptador sobre el base.

## Casos de uso

- Investigación sobre entrenamiento MoE: el repositorio conserva estados de optimizador y trainer, lo que permite estudiar la evolución del entrenamiento de un adaptador LoRA sobre un base MoE con enrutamiento top-8.
- Reproducibilidad y auditoría: la preservación byte a byte de metadatos originales bajo `original_metadata/` y el manifiesto `UPLOAD_MANIFEST.json` facilitan la verificación de la procedencia de cada fichero.
- Estudio de adaptadores LoRA de rango 64: permite analizar el impacto del rango y del número de pasos (500k) en el comportamiento del adaptador sobre el base.
- Fine-tuning experimental multilingüe: sirve como punto de partida para experimentos de adaptación lingüística, cargando explícitamente el base Marco-Mini-Base.
- Análisis de checkpoints intermedios: aunque el autor advierte que no todos son reanudables, los que conservan pesos permiten comparar estados intermedios del entrenamiento.
- Docencia y divulgación: útil como ejemplo real de estructura de repositorio de checkpoint de entrenamiento con estados de optimizador y metadatos auditados.
- No se recomienda su uso en producción ni en aplicaciones de usuario final sin una validación adicional del base y del adaptador fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base Marco-Mini-Base, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del base.
- Opciones de despliegue: no disponible para este checkpoint; para inferencia habría que cargar el adaptador sobre el base con frameworks compatibles con LoRA (por ejemplo, PEFT) y el runtime del base (vLLM, llama.cpp, TGI, etc., según formato).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 4,6 GB, lo que incluye pesos del adaptador y posibles estados de entrenamiento.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables de la misma categoría (MoE multilingüe con adaptador LoRA) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un checkpoint de entrenamiento con adaptador LoRA; requiere cargar explícitamente el base lylybig8/Marco-Mini-Base.
- Los checkpoints intermedios sin ficheros de pesos no deben asumirse reanudables, según advierte el propio autor.
- Las configuraciones de adaptador pueden contener rutas de servidor originales; es necesario sustituirlas por las rutas públicas correctas.
- Licencia no especificada: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no detallados: el tag "multilingual" no garantiza cobertura concreta ni calidad por idioma.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- Fecha de creación indicada como 2026-12-14, lo que conviene verificar por posible anomalía en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Mini-hau-500k-top8-lora-r64
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Modelo base: https://huggingface.co/lylybig8/Marco-Mini-Base
- Manifiesto de subida: UPLOAD_MANIFEST.json (dentro del repositorio)
