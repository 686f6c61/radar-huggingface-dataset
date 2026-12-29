# Grawnch/Hy4.1-Flash-Engram-FP8-Lossless

## Resumen

Grawnch/Hy4.1-Flash-Engram-FP8-Lossless es un paquete de tablas Engram en formato FP8_ROW diseñado como complemento opcional para checkpoints del modelo Tencent Hy4.1-Flash en su variante Weave (WV-v8.1 / WV-v8.2 Dual-Slab Slip-Knot). No es un modelo completo, sino un conjunto de cuatro shards safetensors que sustituyen las tablas Engram originales en BF16 de un checkpoint Weave ya existente, reduciendo su tamaño un 49 % sin pérdida de precisión.

El pack almacena cada fila de 96 dimensiones en 98 bytes (96 bytes en float8_e4m3fn más 2 bytes de escala float16), lo que equivale a 8,167 bits por peso y reproduce bit a bit la salida BF16 original del modelo base (0,0 ULP, verificado con torch.equal). El paquete ocupa 60,24 GiB frente a los 118,02 GiB de las tablas BF16 originales, con cuatro shards de 15,06 GiB cada uno.

Es relevante porque las tablas Engram se cargan desde RAM del host o mediante mmap de la caché de páginas del sistema operativo, sin consumir VRAM adicional en GPU. Esto elimina el suelo de cuantización Q4_G32 que lastraba las tablas Engram en despliegues con poca memoria de vídeo y mejora la localidad de mmap al mantener payload y escala contiguos en un único par de líneas de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas Engram en formato FP8_ROW para checkpoints Weave WV-v8.1 / WV-v8.2 Dual-Slab Slip-Knot (no es un modelo completo) |
| Parametros totales | No disponible (el pack contiene 4 tablas de 164.994.380 filas × 98 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8_ROW: float8_e4m3fn con escala float16 por fila (98 B/row, 8,167 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards de 15,06 GiB cada uno) |

## Arquitectura y entrenamiento

El paquete no incluye un modelo entrenado, sino que representa las tablas Engram del modelo base tencent/Hy4.1-flash en un formato de almacenamiento concreto. Cada fila de la tabla tiene 96 dimensiones: 96 bytes de float8_e4m3fn y 2 bytes de escala float16, lo que da 98 bytes por fila. El modelo base aplica cuantización dinámica float8_e4m3fn por vector de cabeza (amax(|x_bf16|) / 448,0) en cada lookup Engram de 96 dimensiones dentro de HYV4FlashEngramLayer; el pack almacena esos bytes exactos junto con la escala, por lo que la reconstrucción reproduce la salida BF16 bit a bit.

El diseño técnico se apoya en tres decisiones: almacenamiento inline de payload y escala en 98 bytes por fila para reducir a la mitad los fallos de página en lookups mmap aleatorios; streaming desde RAM del host mediante gather con UVA o mediante mmap de la caché de páginas cuando no se fija memoria (FORCE_PINNED_GATHER en hosts Windows WDDM con 64 GB o menos de RAM); y autodetección sin configuración mediante wv-serve (hy41_loader.rs) y Hy41V81Runner, que reconocen engram.L{01,11,21,31}.fp8_row_98b sin flags adicionales. No se dispone de datos sobre entrenamiento, dataset, RLHF o DPO porque el paquete es una conversión de pesos del modelo base.

## Capacidades

- Sustitución directa de las tablas Engram en checkpoints Weave de Hy4.1-Flash con cuatro archivos safetensors (engram_L01, L11, L21 y L31).
- Reconstrucción bit-exacta (0,0 ULP, torch.equal) de la salida BF16 de las tablas Engram originales.
- Ahorro de memoria de vídeo: las tablas se cargan desde RAM del host o mmap, sin consumir VRAM adicional en GPU.
- Reducción de tamaño total de las tablas Engram de 118,02 GiB a 60,24 GiB (-49,0 %).
- Autodetección sin configuración en wv-serve y Hy41V81Runner.
- No soporta generación de texto, código, tool calling, agentes, capacidades multilingües ni visión por sí mismo: hereda esas capacidades del checkpoint Weave al que se acopla, que no se detalla en la información disponible.

## Casos de uso

- Despliegue de Hy4.1-Flash en hosts con VRAM limitada: sustituir las tablas BF16 de 118,02 GiB por este pack de 60,24 GiB permite cargar las tablas Engram en RAM del host y mmap sin ocupar VRAM adicional, dejando más memoria de vídeo para los pesos del transformer.
- Ejecución en estaciones con 64 GB o menos de RAM en Windows WDDM: con FORCE_PINNED_GATHER, el pack mantiene las tablas en la caché de páginas del sistema operativo y evita el bloqueo que provoca el pinning de memoria no paginada en esos hosts.
- Reducción de latencia en lookups Engram aleatorios: al almacenar payload y escala inline en 98 bytes por fila, cada acceso mmap provoca un único fallo de página en lugar de dos, lo que acelera la recuperación de embeddings Engram en inferencia.
- Sustitución rápida en pipelines existentes: descargar los cuatro shards y reemplazar o enlazar los archivos engram_L*.safetensors del directorio del checkpoint Weave es suficiente, sin cambios en la lógica de carga gracias a la autodetección en hy41_loader.rs.
- Comparación y auditoría de precisión: investigar el impacto de la cuantización de las tablas Engram con una referencia bit-exacta (torch.equal) frente a otros formatos como Q4_G32.
- Distribución de checkpoints con menor huella de disco: empaquetar Hy4.1-Flash Weave junto a este pack reduce en aproximadamente 57,8 GiB el tamaño total de las tablas Engram para artefactos de despliegue o réplica entre nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo consta la verificación de paridad bit-exacta (torch.equal, 0,0 ULP) frente a la salida BF16 original de las tablas Engram en los cuatro shards, y el dato de tamaño (60,24 GiB frente a 118,02 GiB en BF16).

## Requisitos de hardware

- VRAM adicional en GPU: 0 bytes, ya que las tablas se cargan desde RAM del host (gather con UVA) o mediante mmap de la caché de páginas; no se fija memoria si el host tiene 64 GB o menos de RAM en Windows WDDM.
- RAM del host: debe poder alojar las tablas en memoria (alrededor de 60,24 GiB en disco; el consumo en RAM depende de la parte residente en caché de páginas y del modo de carga elegido).
- Almacenamiento: 60,24 GiB para los cuatro shards safetensors de 15,06 GiB cada uno.
- GPU recomendadas: no disponible; la VRAM requerida la determinan los pesos del checkpoint Weave al que se acopla el pack, no el pack en sí.
- Cabeza en GPU consumer: no disponible (depende del checkpoint base; el pack no añade requisito de VRAM).
- Opciones de despliegue: wv-serve (hy41_loader.rs) y Hy41V81Runner con autodetección de engram.L{01,11,21,31}.fp8_row_98b; integración mediante huggingface-cli download en el directorio del checkpoint Weave.
- Latencia y throughput estimados: no disponible; el único indicio es la mejora de localidad en mmap (1 fallo de página por lookup frente a 2) y la reducción de tamaño del 49 % frente a BF16.

## Comparativa con modelos similares

| Alternativa | Tipo | Tamano | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Tablas Engram BF16 de tencent/Hy4.1-flash | Original en BF16 | 118,02 GiB | BF16 | No disponible (modelo base de Tencent, con restricciones de uso) | Referencia de paridad; mayor tamaño y consumo de RAM o VRAM |
| Q4_G32 Engram (formato cuantizado) | Cuantizado en 4 bits | No disponible | Q4 con grupo 32 | No disponible | Introduce un suelo de cuantización que el pack FP8_ROW elimina |
| Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-Weave | Checkpoint Weave completo | No disponible | 3,51 bpw | no disponible | Checkpoint compatible en el que se puede incrustar este pack |
| Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-NVFP4-Weave | Checkpoint Weave completo | No disponible | NVFP4 | no disponible | Checkpoint compatible alternativo |
| Grawnch/Hy4.1-Flash-2.25bpw-Weave y 1.74bpw-Weave | Checkpoints Weave completos | No disponible | 2,25 y 1,74 bpw | no disponible | Checkpoints compatibles de menor tamaño |

## Limitaciones y advertencias

- No es un modelo autónomo: sin un checkpoint Weave de Hy4.1-Flash compatible no puede usarse; el propio nombre y la model card indican que es un complemento opcional.
- Paridad verificada solo frente a la salida BF16 de las tablas Engram; no se han publicado métricas de calidad downstream ni benchmarks.
- Depende de implementaciones de carga concretas (wv-serve y Hy41V81Runner) para la autodetección; otros runners pueden no reconocer el tensor key engram.L01.fp8_row_98b.
- En hosts Windows WDDM con 64 GB o menos de RAM se recurre a FORCE_PINNED_GATHER sobre la caché de páginas, lo que puede afectar al rendimiento y a la latencia en comparación con memoria fijada.
- Se desconoce si existen requisitos de atribución derivados del modelo base tencent/Hy4.1-flash; la licencia del pack es Apache-2.0, pero conviene revisar las condiciones del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-29; no hay evidencia de uso comunitario ni mantenimiento.
- Idiomas soportados e idiomas de las tablas no disponibles; se heredan del checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-Engram-FP8-Lossless
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Checkpoints compatibles: Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-Weave, Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-NVFP4-Weave, Grawnch/Hy4.1-Flash-2.25bpw-Weave y Grawnch/Hy4.1-Flash-1.74bpw-Weave (repositorios en Hugging Face del mismo autor).
